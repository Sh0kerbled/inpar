from datetime import timedelta
from decimal import Decimal
from unittest import mock

import requests
from django.contrib.auth.models import User
from django.core.cache import cache
from django.db import connection
from django.test import RequestFactory, SimpleTestCase
from django.test.utils import CaptureQueriesContext
from django.utils import timezone
from rest_framework.test import APITestCase

from .models import Category, Product
from .seo_views import bot_render_view
from .utils import RATE_CACHE_KEY, get_usd_to_kzt_rate


class BotRenderTests(SimpleTestCase):
    def get(self, path):
        return bot_render_view(RequestFactory().get("/seo/bot-render/", {"path": path}))

    def test_projects_have_own_canonical(self):
        for prefix in ("", "/kz", "/en"):
            response = self.get(f"{prefix}/projects")
            self.assertContains(response, f'rel="canonical" href="https://inpar.kz{prefix}/projects"')
            self.assertContains(response, "Khan Shatyr")

    def test_home_canonical_matches_hreflang(self):
        for path, url in (("/", "https://inpar.kz/"), ("/kz", "https://inpar.kz/kz"), ("/en/", "https://inpar.kz/en")):
            self.assertContains(self.get(path), f'rel="canonical" href="{url}"')

    def test_unknown_paths_are_404(self):
        for path in ("/no-such-page", "/services/no-such-service", "/kz/nope"):
            self.assertEqual(self.get(path).status_code, 404)

    def test_service_sections(self):
        response = self.get("/services/mcc-cabinets")
        for heading in ("Возможности и преимущества", "Этапы реализации", "Часто задаваемые вопросы (FAQ)"):
            self.assertContains(response, f"<h2>{heading}</h2>", count=1)


def rss(*rates):
    """Fake nationalbank.kz response"""
    items = "".join(f"<item><title>{code}</title><description>{value}</description></item>" for code, value in rates)
    response = mock.Mock()
    response.content = f"<rss><channel>{items}</channel></rss>".encode()
    return response


class ApiTestCase(APITestCase):
    """Empty cache and no outbound HTTP"""

    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)
        patcher = mock.patch("api.utils.requests.get", return_value=rss(("USD", "500")))
        self.rate_request = patcher.start()
        self.addCleanup(patcher.stop)

    def make_products(self, count, **fields):
        fields.setdefault("price_usd", Decimal("10.00"))
        fields.setdefault("name", "Cabinet")
        return [Product.objects.create(**fields) for _ in range(count)]

    def login_admin(self):
        self.client.force_authenticate(User.objects.create_user("admin", password="x", is_staff=True))

    def get_products(self, **params):
        response = self.client.get("/api/products/", params)
        self.assertEqual(response.status_code, 200, response.content)
        return response.data

    def walk_pages(self, **params):
        ids, page = [], 1
        while True:
            data = self.get_products(page=page, **params)
            ids += [item["id"] for item in data["results"]]
            if not data["next"]:
                return ids
            page += 1


class ProductPaginationTests(ApiTestCase):
    def test_plain_array_without_paging_params(self):
        self.make_products(50)
        for params in ({}, {"ordering": "name", "search": "Cab", "price_min": "1"}):
            data = self.get_products(**params)
            self.assertIsInstance(data, list)
            self.assertEqual(len(data), 50)

    def test_paginated_shape_and_page_sizes(self):
        self.make_products(60)
        data = self.get_products(page=1)
        self.assertEqual(set(data), {"count", "next", "previous", "results"})
        self.assertEqual((data["count"], len(data["results"])), (60, 12))
        self.assertIsNone(data["previous"])
        self.assertIn("page=2", data["next"])
        self.assertEqual(
            set(data["results"][0]),
            {"id", "sku", "name", "price_usd", "price_kzt", "wholesale_price_usd", "wholesale_price_kzt",
             "min_wholesale_quantity", "main_image", "category_name", "category", "stock_quantity"},
        )
        self.assertEqual(len(self.get_products(page_size=5)["results"]), 5)
        self.assertEqual(len(self.get_products(page_size=1000)["results"]), 48)
        self.assertEqual(len(self.get_products(page_size="abc")["results"]), 12)
        self.assertEqual(self.client.get("/api/products/", {"page": 99}).status_code, 404)

    def test_pages_are_stable_when_sort_values_are_identical(self):
        ids = [product.id for product in self.make_products(30)]
        Product.objects.update(created_at=timezone.now())
        for ordering in (None, "created_at", "-created_at", "price_usd", "-price_usd", "name",
                         "stock_quantity", "wholesale_price_usd", "nonsense"):
            params = {"ordering": ordering} if ordering else {}
            with self.subTest(ordering=ordering):
                self.assertEqual(self.walk_pages(page_size=7, **params), sorted(ids, reverse=True))

    def test_default_ordering_is_newest_first(self):
        older, newer = self.make_products(2)
        Product.objects.filter(id=newer.id).update(created_at=timezone.now() - timedelta(days=1))
        self.assertEqual([item["id"] for item in self.get_products()], [older.id, newer.id])

    def test_price_ordering(self):
        for price in ("30.00", "10.00", "20.00"):
            self.make_products(1, price_usd=Decimal(price))
        for ordering, expected in (("price_usd", ["10.00", "20.00", "30.00"]),
                                   ("-price_usd", ["30.00", "20.00", "10.00"])):
            data = self.get_products(ordering=ordering, page=1)
            self.assertEqual([item["price_usd"] for item in data["results"]], expected)

    def test_search_and_category_with_paging(self):
        racks = Category.objects.create(name="Racks")
        other = Category.objects.create(name="Other")
        wanted = self.make_products(5, name="Server rack", category=racks)
        self.make_products(3, name="Cable", category=racks)
        self.make_products(3, name="Server rack", category=other)

        data = self.get_products(search="rack", category=racks.id, page_size=2)
        self.assertEqual(data["count"], 5)
        self.assertIn(f"category={racks.id}", data["next"])
        self.assertIn("search=rack", data["next"])
        self.assertEqual(
            self.walk_pages(search="rack", category=racks.id, page_size=2),
            sorted((product.id for product in wanted), reverse=True),
        )

    def test_query_count_does_not_grow_with_products(self):
        def count_queries():
            with CaptureQueriesContext(connection) as queries:
                self.get_products(page_size=48)
            return len(queries)

        self.make_products(2, category=Category.objects.create(name="A"))
        few = count_queries()
        for number in range(20):
            self.make_products(1, category=Category.objects.create(name=f"C{number}"))
        self.assertEqual(count_queries(), few)
        self.assertEqual(few, 2)


class ProductFilterTests(ApiTestCase):
    def test_price_range(self):
        for price in ("1.00", "2.17", "3.00"):
            self.make_products(1, price_usd=Decimal(price))

        def prices(**params):
            return sorted(item["price_usd"] for item in self.get_products(**params))

        self.assertEqual(prices(price_min="2.17"), ["2.17", "3.00"])
        self.assertEqual(prices(price_max="2.1739130434782608"), ["1.00", "2.17"])
        self.assertEqual(prices(price_min="", price_max="", category=""), ["1.00", "2.17", "3.00"])

    def test_bad_price_is_400(self):
        for name in ("price_min", "price_max"):
            for value in ("abc", "1,5", "NaN", "sNaN", "Infinity", "-inf", "1e1000000", "1e-1000000"):
                with self.subTest(name=name, value=value):
                    response = self.client.get("/api/products/", {name: value})
                    self.assertEqual(response.status_code, 400)
                    self.assertIn(name, response.data)

    def test_bad_category_is_400(self):
        for value in ("abc", "-1", "1.5", "999999", "9" * 30, "\u00b2"):
            with self.subTest(value=value):
                response = self.client.get("/api/products/", {"category": value, "page": 1})
                self.assertEqual(response.status_code, 400)
                self.assertIn("category", response.data)

    def test_bad_filter_is_400_in_browsable_api(self):
        for params in ({"category": "abc"}, {"price_min": "abc"}):
            response = self.client.get("/api/products/", params, HTTP_ACCEPT="text/html")
            self.assertEqual(response.status_code, 400)

    def test_special_category_values(self):
        placeholder = Category.objects.create(name="Без категории")
        expected = {
            self.make_products(1)[0].id,
            self.make_products(1, category=placeholder)[0].id,
        }
        self.make_products(1, category=Category.objects.create(name="Racks"))

        for value in ("null", "none", "uncategorized", "without"):
            with self.subTest(value=value):
                self.assertEqual({item["id"] for item in self.get_products(category=value)}, expected)
                self.assertEqual(self.get_products(category=value, page=1)["count"], 2)

    def test_inactive_products_are_hidden_from_public(self):
        visible = self.make_products(1)[0]
        hidden = self.make_products(1, is_active=False)[0]

        self.assertEqual([item["id"] for item in self.get_products()], [visible.id])
        self.assertEqual(self.get_products(page=1)["count"], 1)
        self.assertEqual(self.get_products(is_active="false"), [])
        self.assertEqual(self.client.get(f"/api/products/{hidden.id}/").status_code, 404)

        self.login_admin()
        self.assertEqual(len(self.get_products()), 2)
        self.assertEqual([item["id"] for item in self.get_products(is_active="false")], [hidden.id])

    def test_image_urls_are_https_behind_proxy(self):
        product = self.make_products(1, main_image="products/a.jpg")[0]
        headers = {"HTTP_X_FORWARDED_PROTO": "https", "HTTP_HOST": "testserver"}  # as nginx sends them

        listed = self.client.get("/api/products/", **headers).data[0]
        self.assertEqual(listed["main_image"], "https://testserver/media/products/a.jpg")
        detail = self.client.get(f"/api/products/{product.id}/", **headers).data
        self.assertEqual(detail["main_image"], "https://testserver/media/products/a.jpg")
        self.assertTrue(self.client.get("/api/products/", {"page_size": 1}).data["results"][0]
                        ["main_image"].startswith("http://"))


class ExchangeRateTests(ApiTestCase):
    def test_failure_costs_one_request_for_a_whole_list(self):
        self.rate_request.side_effect = requests.Timeout
        self.make_products(10, wholesale_price_usd=Decimal("5.00"))

        with self.assertLogs("api.utils", "ERROR"):
            data = self.get_products()
        self.get_products(page=1)

        self.assertEqual(self.rate_request.call_count, 1)
        self.assertEqual(data[0]["price_kzt"], Decimal("4600.00"))
        self.assertEqual(data[0]["wholesale_price_kzt"], Decimal("2300.00"))

    def test_last_good_rate_is_preferred_over_fallback(self):
        self.assertEqual(get_usd_to_kzt_rate(), Decimal("500"))
        cache.delete(RATE_CACHE_KEY)  # the hourly value expires
        self.rate_request.side_effect = requests.ConnectionError

        with self.assertLogs("api.utils", "ERROR"):
            rate = get_usd_to_kzt_rate()
        self.assertIsInstance(rate, Decimal)
        self.assertEqual(rate, Decimal("500"))
        self.assertEqual(get_usd_to_kzt_rate(), Decimal("500"))
        self.assertEqual(self.rate_request.call_count, 2)

    def test_unusable_responses_are_failures(self):
        for response in (rss(("EUR", "600")), rss(), rss(("USD", "NaN")), rss(("USD", "0")), rss(("USD", "x"))):
            with self.subTest(body=response.content):
                cache.clear()
                self.rate_request.reset_mock()
                self.rate_request.return_value = response
                with self.assertLogs("api.utils", "ERROR"):
                    self.assertEqual(get_usd_to_kzt_rate(), Decimal("460"))
                self.assertEqual(get_usd_to_kzt_rate(), Decimal("460"))
                self.assertEqual(self.rate_request.call_count, 1)


class CategoryCountTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.racks = Category.objects.create(name="Racks")
        self.cables = Category.objects.create(name="Cables")
        self.make_products(2, category=self.racks)
        self.make_products(1, category=self.racks, is_active=False)

    def counts(self):
        return [(item["name"], item["products_count"]) for item in self.client.get("/api/categories/").data]

    def test_public_counts_active_products_and_admin_counts_all(self):
        self.assertEqual(self.counts(), [("Cables", 0), ("Racks", 2)])
        self.assertEqual(self.client.get(f"/api/categories/{self.racks.id}/").data["products_count"], 2)
        self.login_admin()
        self.assertEqual(self.counts(), [("Cables", 0), ("Racks", 3)])

    def test_create_and_update_responses(self):
        self.login_admin()
        response = self.client.post("/api/categories/", {"name": "New"})
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(response.data["products_count"], 0)

        response = self.client.patch(f"/api/categories/{self.racks.id}/", {"name": "Server racks"})
        self.assertEqual(response.status_code, 200, response.content)
        self.assertEqual(response.data["products_count"], 3)

    def test_one_query_for_the_list(self):
        for number in range(10):
            Category.objects.create(name=f"C{number}")
        with self.assertNumQueries(1):
            self.client.get("/api/categories/")
