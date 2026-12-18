from django.test import RequestFactory, SimpleTestCase

from .seo_views import bot_render_view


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
