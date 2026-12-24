<script setup>
import { computed, onBeforeUnmount, watch } from "vue";
import { useI18n } from "vue-i18n";
import { useRoute, useRouter } from "vue-router";
import { ArrowLeft, ArrowRight, MessageCircle, Phone, RotateCcw } from "lucide-vue-next";
import Navbar from "../components/Navbar.vue";
import AppFooter from "../components/AppFooter.vue";
import ContactSection from "../components/ContactSection.vue";
import ProductCard from "../components/ProductCard.vue";
import ProductGallery from "../components/ProductGallery.vue";
import { useProduct } from "../composables/useProduct";
import { NO_CATEGORY } from "../stores/catalog";
import { productSeo, relatedServices } from "../content/catalog";
import { formatNiceKztPrice, productPrices } from "../services/price";
import { updateSEO } from "../utils/seo";
import { waLink, PHONE, WHATSAPP_DISPLAY } from "../utils/whatsapp";

const BASE_URL = "https://inpar.kz";

const route = useRoute();
const router = useRouter();
const { t, locale } = useI18n();
const prefix = computed(() => (locale.value === "ru" ? "" : `/${locale.value}`));
const { product, related, status, load, cancel } = useProduct();

// The same component serves every product, so follow the id, not just the mount.
watch(
  () => (route.name === "ProductDetail" ? route.params.id : null),
  (id) => id && load(id),
  { immediate: true },
);
onBeforeUnmount(cancel);

const canonical = computed(() => `${BASE_URL}${prefix.value}/products/${route.params.id}`);
const prices = computed(() => (product.value ? productPrices(product.value) : {}));
const inStock = computed(() => product.value?.stock_quantity > 0);
const hasCategory = computed(() => !!product.value?.category_name && product.value.category_name !== NO_CATEGORY);
const images = computed(() => {
  const p = product.value;
  if (!p) return [];
  return [...new Set([p.main_image, ...(p.images || []).map((i) => i.image)].filter(Boolean))];
});
const services = computed(() => (product.value ? relatedServices(product.value) : []));

const mainPrice = computed(() => prices.value.retail || prices.value.wholesale || t("catalog.priceOnRequest"));
const wholesaleText = computed(() => {
  const { wholesale, minQty } = prices.value;
  return wholesale ? `${t("catalog.wholesaleFrom", { qty: minQty })}: ${wholesale}` : "";
});

const orderLink = computed(() => {
  if (!product.value) return waLink(locale.value);
  const { retail } = prices.value;
  const price = [retail, wholesaleText.value].filter(Boolean).join(", ") || t("catalog.priceOnRequest");
  return waLink(locale.value, t("catalog.whatsappMessage", { name: product.value.name, price, url: canonical.value }));
});
const volumeLink = computed(() =>
  waLink(locale.value, t("catalog.volumeMessage", { name: product.value?.name, url: canonical.value })),
);

/* "Back to catalog" goes back in history when the catalog is there, keeping filters and position.
   history.state.catalogDepth carries that through a chain of "similar products". */
const catalogDepth = computed(() => {
  if (!route.fullPath) return 0; // re-read history.state after every navigation
  const state = window.history.state;
  if (/^(\/(kz|en))?\/products\/?([?#]|$)/.test(state?.back || "")) return 1;
  return state?.catalogDepth || 0;
});
const backToCatalog = (event) => {
  if (event.button || event.metaKey || event.ctrlKey || event.shiftKey) return; // new tab etc.
  event.preventDefault();
  if (catalogDepth.value) router.go(-catalogDepth.value);
  else router.push(`${prefix.value}/products`);
};
const relatedLink = (id) => ({
  path: `${prefix.value}/products/${id}`,
  state: { catalogDepth: catalogDepth.value ? catalogDepth.value + 1 : 0 },
});

/* SEO. Runs on every state change, so the previous product's title and JSON-LD never linger. */
watch(
  [product, status, locale],
  () => {
    if (route.name !== "ProductDetail") return;
    const seo = productSeo[locale.value] || productSeo.ru;
    const base = { url: canonical.value, path: `/products/${route.params.id}`, lang: locale.value };
    const p = product.value;
    if (!p) {
      updateSEO({ ...base, ...(status.value === "notFound" && { title: seo.notFound }) });
      return;
    }

    const image = p.main_image || `${BASE_URL}/assets/sticker-CGlHhmMq.png`;
    const own = locale.value === "ru" && p.description; // descriptions are written in Russian
    const jsonLdProduct = {
      "@context": "https://schema.org/",
      "@type": "Product",
      name: p.name,
      image: [image],
      description: p.description || p.name,
      sku: p.sku || `INPAR-${p.id}`,
    };
    if (prices.value.retail) {
      jsonLdProduct.offers = {
        "@type": "Offer",
        url: canonical.value,
        priceCurrency: "KZT",
        price: formatNiceKztPrice(p.price_kzt),
        availability: `https://schema.org/${inStock.value ? "InStock" : "OutOfStock"}`,
        seller: { "@type": "Organization", name: "INPAR.KZ" },
      };
    }
    const crumbs = [
      [seo.home, `${BASE_URL}${prefix.value || "/"}`],
      [seo.catalog, `${BASE_URL}${prefix.value}/products`],
      [p.name, canonical.value],
    ];

    updateSEO({
      ...base,
      title: seo.title(p.name),
      description: own ? `${p.description.slice(0, 150)}...` : seo.description(p.name, prices.value.retail),
      keywords: seo.keywords(p.name, p.sku || ""),
      image,
      jsonLd: [
        jsonLdProduct,
        {
          "@context": "https://schema.org",
          "@type": "BreadcrumbList",
          itemListElement: crumbs.map(([name, item], i) => ({ "@type": "ListItem", position: i + 1, name, item })),
        },
      ],
    });
  },
  { immediate: true },
);
</script>

<template>
  <div class="min-h-screen bg-paper text-body">
    <!-- On phones this page's own bar replaces the Navbar's once there is a price to show. -->
    <Navbar :contact-bar="status !== 'ready'" />

    <main class="pt-[72px]">
      <div class="max-w-[1320px] mx-auto px-5 lg:px-16 pt-2 pb-14" :aria-busy="status === 'loading'">
        <nav>
          <a :href="`${prefix}/products`" class="inline-flex h-12 items-center gap-2 text-base font-semibold text-ink hover:text-brand" @click="backToCatalog">
            <ArrowLeft class="w-5 h-5" aria-hidden="true" /> {{ t("catalog.backToCatalog") }}
          </a>
        </nav>

        <div v-if="status === 'loading'" class="grid gap-6 lg:grid-cols-2 lg:gap-14">
          <p class="sr-only" role="status">{{ t("catalog.loading") }}</p>
          <div aria-hidden="true" class="mx-auto aspect-square w-full max-w-[560px] rounded-lg border border-line bg-white lg:max-w-[min(560px,max(320px,calc(100svh-260px)))] motion-safe:animate-pulse"></div>
          <div aria-hidden="true" class="flex flex-col gap-4 motion-safe:animate-pulse">
            <div class="h-9 w-4/5 rounded bg-line/60"></div>
            <div class="h-9 w-2/5 rounded bg-line/60"></div>
            <div class="mt-3 h-12 w-1/2 rounded bg-line/60"></div>
            <div class="h-6 w-1/3 rounded bg-line/60"></div>
            <div class="mt-3 h-[60px] w-full rounded-md bg-line/60 sm:w-72"></div>
            <div class="h-12 w-full rounded-md bg-line/60 sm:w-96"></div>
          </div>
        </div>

        <div v-else-if="status !== 'ready'" class="flex flex-col items-center gap-3 py-20 text-center" role="alert">
          <h1 v-if="status === 'notFound'" class="text-3xl font-semibold text-ink">{{ t("catalog.productNotFound") }}</h1>
          <p class="max-w-[44ch] text-lg">{{ t(status === "notFound" ? "catalog.productNotFoundHint" : "catalog.productError") }}</p>
          <div class="mt-3 flex flex-wrap justify-center gap-3">
            <button v-if="status === 'error'" type="button" class="inline-flex h-12 cursor-pointer items-center gap-2 rounded-md bg-ink px-6 font-semibold text-white hover:bg-body" @click="load(route.params.id)">
              <RotateCcw class="w-5 h-5" aria-hidden="true" /> {{ t("catalog.retry") }}
            </button>
            <router-link :to="`${prefix}/products`" class="inline-flex h-12 items-center rounded-md border-[1.5px] border-ink px-6 font-semibold text-ink hover:bg-ink hover:text-white">
              {{ t("catalog.openCatalog") }}
            </router-link>
          </div>
        </div>

        <div v-else class="grid gap-6 lg:grid-cols-2 lg:items-start lg:gap-14">
          <ProductGallery :key="product.id" :images="images" :name="product.name" class="min-w-0 lg:sticky lg:top-24" />

          <div class="min-w-0">
            <p v-if="hasCategory || product.sku" class="mb-2 flex flex-wrap gap-x-4 text-base text-muted">
              <span v-if="hasCategory">{{ product.category_name }}</span>
              <span v-if="product.sku">{{ t("catalog.sku") }}: <span class="text-ink">{{ product.sku }}</span></span>
            </p>
            <h1 class="mb-4 text-2xl sm:text-[28px] lg:text-[32px] leading-tight font-semibold tracking-[-0.02em] text-ink wrap-anywhere">{{ product.name }}</h1>

            <div class="mb-4">
              <p v-if="prices.retail" class="text-base text-muted">{{ t("catalog.retailPrice") }}</p>
              <p v-else-if="prices.wholesale" class="text-base text-muted">{{ t("catalog.wholesaleFrom", { qty: prices.minQty }) }}</p>
              <p class="font-bold tracking-[-0.02em] text-ink" :class="prices.retail || prices.wholesale ? 'text-[38px] leading-tight' : 'text-2xl'">{{ mainPrice }}</p>
              <p v-if="prices.retail && prices.wholesale" class="mt-2 inline-block rounded-md bg-sand px-3 py-1.5 text-lg text-ink">
                {{ t("catalog.wholesaleFrom", { qty: prices.minQty }) }}: <span class="font-bold whitespace-nowrap">{{ prices.wholesale }}</span>
              </p>
              <p class="mt-2 text-lg font-medium" :class="inStock ? 'text-wa' : 'text-muted'">
                {{ inStock ? t("catalog.inStockQty", { qty: product.stock_quantity }) : t("catalog.outOfStock") }}
              </p>
            </div>

            <div class="flex flex-col gap-3 sm:items-start">
              <a :href="orderLink" target="_blank" rel="noopener" class="inline-flex h-[60px] items-center justify-center gap-3 rounded-md bg-wa px-8 text-lg font-semibold text-white transition-colors hover:bg-wa-dark">
                <MessageCircle class="w-5 h-5" aria-hidden="true" /> {{ t("catalog.contactWhatsapp") }}
              </a>
              <div class="flex flex-wrap gap-3">
                <a :href="`tel:${PHONE}`" class="inline-flex min-h-12 flex-1 items-center justify-center gap-2 rounded-md border-[1.5px] border-ink px-5 font-semibold text-ink transition-colors hover:bg-ink hover:text-white sm:flex-none">
                  <Phone class="w-5 h-5" aria-hidden="true" /> {{ t("catalog.call") }}<span class="max-sm:sr-only whitespace-nowrap">{{ WHATSAPP_DISPLAY }}</span>
                </a>
                <a :href="volumeLink" target="_blank" rel="noopener" class="inline-flex min-h-12 flex-1 items-center justify-center rounded-md border-[1.5px] border-line bg-white px-5 py-1 text-center leading-snug font-semibold text-ink transition-colors hover:border-ink sm:flex-none">
                  {{ t("catalog.volumePrice") }}
                </a>
              </div>
            </div>

            <section v-if="product.description" class="mt-8 border-t border-line pt-6">
              <h2 class="mb-2 text-xl font-semibold text-ink">{{ t("catalog.descriptionTitle") }}</h2>
              <p class="max-w-[64ch] whitespace-pre-line wrap-anywhere">{{ product.description }}</p>
            </section>

            <section v-if="product.characteristics?.length" class="mt-8">
              <h2 class="mb-3 text-xl font-semibold text-ink">{{ t("catalog.characteristics") }}</h2>
              <dl class="border-t border-line">
                <div v-for="char in product.characteristics" :key="char.id" class="grid grid-cols-[2fr_3fr] gap-4 border-b border-line py-3">
                  <dt class="text-muted wrap-anywhere">{{ char.name }}</dt>
                  <dd class="font-medium text-ink wrap-anywhere">{{ char.value }}</dd>
                </div>
              </dl>
            </section>

            <section v-if="services.length" class="mt-8 border-t border-line pt-6">
              <h2 class="mb-3 text-xl font-semibold text-ink">{{ t("catalog.applications") }}</h2>
              <ul class="flex flex-wrap gap-2">
                <li v-for="s in services" :key="s.slug">
                  <router-link :to="`${prefix}/services/${s.slug}`" class="inline-flex min-h-11 items-center gap-2 rounded-md border border-line bg-white px-4 py-1.5 text-base leading-snug font-medium text-ink hover:border-ink">
                    {{ s.title[locale] || s.title.ru }} <ArrowRight class="w-4 h-4 shrink-0 text-brand" aria-hidden="true" />
                  </router-link>
                </li>
              </ul>
            </section>
          </div>
        </div>

        <section v-if="status === 'ready' && related.length" class="mt-16">
          <h2 class="mb-5 text-[clamp(24px,2.6vw,34px)] leading-tight font-semibold tracking-[-0.02em] text-ink">
            {{ t(hasCategory ? "catalog.similar" : "catalog.other") }}
          </h2>
          <ul class="grid grid-cols-2 gap-3 sm:gap-5 lg:grid-cols-4">
            <li v-for="item in related" :key="item.id">
              <ProductCard :product="item" :to="relatedLink(item.id)" heading="h3" />
            </li>
          </ul>
        </section>
      </div>
    </main>

    <ContactSection />
    <AppFooter />

    <!-- Phones and tablets: price and order button stay under the thumb. body already has room for it. -->
    <div v-if="status === 'ready'" class="lg:hidden fixed bottom-0 inset-x-0 z-40 flex items-center gap-2.5 border-t border-line bg-white px-3 py-2.5 pb-[max(0.625rem,env(safe-area-inset-bottom))]">
      <p class="min-w-0 flex-1 font-bold leading-tight text-ink" :class="prices.retail || prices.wholesale ? 'text-xl' : 'text-base'">
        {{ mainPrice }}
        <span v-if="!prices.retail && prices.wholesale" class="block text-[13px] font-normal text-muted">{{ t("catalog.wholesaleFrom", { qty: prices.minQty }) }}</span>
      </p>
      <a :href="`tel:${PHONE}`" :aria-label="t('catalog.call')" class="max-[359px]:hidden inline-flex h-12 w-12 shrink-0 items-center justify-center rounded-xl border-2 border-line text-ink">
        <Phone class="w-5 h-5" aria-hidden="true" />
      </a>
      <a :href="orderLink" target="_blank" rel="noopener" class="inline-flex h-12 shrink-0 items-center justify-center gap-2 rounded-xl bg-wa px-4 font-semibold text-white">
        <MessageCircle class="w-5 h-5" aria-hidden="true" /> WhatsApp
      </a>
    </div>
  </div>
</template>
