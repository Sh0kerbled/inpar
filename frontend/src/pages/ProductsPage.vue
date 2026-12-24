<script setup>
import { computed, nextTick, onBeforeUnmount, ref, watch } from "vue";
import { useI18n } from "vue-i18n";
import { useRoute, useRouter } from "vue-router";
import { useIntersectionObserver } from "@vueuse/core";
import { ChevronDown, MessageCircle, PackageSearch, RotateCcw, Search, X } from "lucide-vue-next";
import Navbar from "@/components/Navbar.vue";
import AppFooter from "@/components/AppFooter.vue";
import ProductCard from "@/components/ProductCard.vue";
import ProductCardSkeleton from "@/components/ProductCardSkeleton.vue";
import { useCatalogStore, filtersFromQuery, PAGE_SIZE } from "../stores/catalog";
import { catalogSeo } from "../content/catalog";
import { updateSEO } from "../utils/seo";
import { waLink } from "../utils/whatsapp";

const SEARCH_DELAY = 300;
const PRELOAD_MARGIN = 400; // px below the screen at which the next page is requested
const CACHE_AGE = 5 * 60 * 1000;

const route = useRoute();
const router = useRouter();
const { t, locale } = useI18n();
const catalog = useCatalogStore();
const prefix = computed(() => (locale.value === "ru" ? "" : `/${locale.value}`));

// The route changes before this page is unmounted, so ignore every other route.
const onCatalog = () => route.name === "Products";
const filters = computed(() => filtersFromQuery(route.query));
const hasFilters = computed(() => Object.values(filters.value).some(Boolean));

/* Filters: URL query -> store */
const searchText = ref(filters.value.search);
let writtenSearch = filters.value.search; // what this page last put into the URL
let searchTimer;

const resultsTop = ref(null);
// After a filter change, don't leave the visitor in the middle of the new list.
const scrollToResults = () => {
  const el = resultsTop.value;
  if (el && el.getBoundingClientRect().top < 144) el.scrollIntoView({ behavior: "instant", block: "start" });
};

// Coming back from a product keeps the list however old it is, or the scroll position would be lost.
const cameBack = !!window.history.state?.forward;

watch(
  () => (onCatalog() ? JSON.stringify(filters.value) : null),
  (value, previous) => {
    if (!value) return;
    const wanted = JSON.parse(value);
    if (wanted.search !== writtenSearch) {
      // The URL changed from outside (link, reset, Back): show it in the input.
      clearTimeout(searchTimer);
      searchText.value = writtenSearch = wanted.search;
    }
    catalog.load(wanted, { maxAge: previous === undefined && !cameBack ? CACHE_AGE : Infinity });
    if (previous !== undefined) scrollToResults();
  },
  { immediate: true },
);
catalog.loadCategories();

const setQuery = (patch) => {
  const query = { ...route.query, ...patch };
  for (const name of Object.keys(patch)) if (!query[name]) delete query[name];
  router.replace({ query });
};

const applySearch = () => {
  clearTimeout(searchTimer);
  writtenSearch = searchText.value.trim();
  if (onCatalog() && writtenSearch !== filters.value.search) setQuery({ search: writtenSearch });
};
const onSearchInput = () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(applySearch, SEARCH_DELAY);
};
onBeforeUnmount(() => clearTimeout(searchTimer));

const resetFilters = () => {
  clearTimeout(searchTimer);
  searchText.value = writtenSearch = "";
  setQuery({ search: "", category: "", ordering: "" });
};

const retry = () => catalog.load(filters.value);

/* Infinite scroll */
const sentinel = ref(null);
const grid = ref(null);

const loadIfNear = async () => {
  await nextTick();
  const el = sentinel.value;
  if (el && catalog.canLoadMore && el.getBoundingClientRect().top <= window.innerHeight + PRELOAD_MARGIN) {
    catalog.loadMore();
  }
};
useIntersectionObserver(
  sentinel,
  (entries) => entries.at(-1).isIntersecting && loadIfNear(),
  { rootMargin: `0px 0px ${PRELOAD_MARGIN}px 0px` },
);
// The observer stays silent while the sentinel remains visible (tall screens): look again after each page.
watch(() => catalog.canLoadMore, (can) => can && loadIfNear(), { flush: "post" });

const showMore = async () => {
  const before = catalog.items.length;
  await catalog.loadMore();
  await nextTick();
  // Keyboard users continue from the first new product, not from the button below them.
  if (catalog.items.length > before) grid.value?.querySelectorAll("a")[before]?.focus({ preventScroll: true });
};

/* What to show */
const firstLoad = computed(() => catalog.isLoading && !catalog.items.length);
const isEmpty = computed(() => !catalog.isLoading && !catalog.error && !catalog.items.length);
const appending = computed(() =>
  catalog.isLoadingMore ? Math.max(1, Math.min(PAGE_SIZE, catalog.count - catalog.items.length)) : 0,
);
const askLink = computed(() =>
  waLink(
    locale.value,
    filters.value.search
      ? t("catalog.askMessageQuery", { query: filters.value.search })
      : t("catalog.askMessage"),
  ),
);

watch(
  locale,
  (l) => {
    if (!onCatalog()) return;
    updateSEO({
      ...(catalogSeo[l] || catalogSeo.ru),
      url: `https://inpar.kz${prefix.value}/products`,
      path: "/products",
      lang: l,
    });
  },
  { immediate: true },
);

const gridClass = "grid grid-cols-2 gap-3 sm:gap-5 md:grid-cols-3 lg:grid-cols-4";
</script>

<template>
  <Navbar />
  <main class="min-h-screen bg-paper pt-[72px] pb-16 text-body">
    <header class="max-w-[1320px] mx-auto px-5 lg:px-16 pt-5 pb-4 lg:pt-8">
      <h1 class="text-[clamp(30px,3.4vw,44px)] leading-tight font-semibold tracking-[-0.025em] text-ink">{{ t("catalog.title") }}</h1>
      <p class="text-base sm:text-lg leading-snug">{{ t("catalog.description") }}</p>
    </header>

    <!-- Sticks under the Navbar, and moves to the top edge when the Navbar hides itself. -->
    <div class="sticky top-[72px] [html[data-nav-hidden]_&]:top-0 z-30 border-y border-line bg-paper [transition:top_0.3s_cubic-bezier(0.22,1,0.36,1)]">
      <form role="search" class="max-w-[1320px] mx-auto px-5 lg:px-16 py-2 flex gap-2 sm:gap-3" @submit.prevent="applySearch">
        <div class="relative flex-1 min-w-0">
          <Search class="pointer-events-none absolute left-3 top-1/2 w-5 h-5 -translate-y-1/2 text-muted" aria-hidden="true" />
          <input
            v-model="searchText"
            type="search"
            enterkeyhint="search"
            autocomplete="off"
            maxlength="100"
            :aria-label="t('catalog.search')"
            :placeholder="t('catalog.searchPlaceholder')"
            class="h-12 w-full rounded-md border border-line bg-white pl-10 pr-3 text-base text-ink placeholder:text-muted focus:border-ink"
            @input="onSearchInput"
          />
        </div>
        <div class="relative w-[9.5rem] shrink-0 sm:w-60">
          <select
            :value="filters.ordering"
            :aria-label="t('catalog.sorting')"
            class="h-12 w-full cursor-pointer appearance-none truncate rounded-md border border-line bg-white pl-3 pr-8 text-base text-ink focus:border-ink"
            @change="setQuery({ ordering: $event.target.value })"
          >
            <option value="">{{ t("catalog.sortDefault") }}</option>
            <option value="price_usd">{{ t("catalog.sortPriceAsc") }}</option>
            <option value="-price_usd">{{ t("catalog.sortPriceDesc") }}</option>
            <option value="name">{{ t("catalog.sortName") }}</option>
            <option value="-created_at">{{ t("catalog.sortNew") }}</option>
          </select>
          <ChevronDown class="pointer-events-none absolute right-2.5 top-1/2 w-4 h-4 -translate-y-1/2 text-muted" aria-hidden="true" />
        </div>
      </form>
    </div>

    <div class="max-w-[1320px] mx-auto px-5 lg:px-16 pt-3">
      <!-- With the page's scroll-padding this lands just under the Navbar and the toolbar. -->
      <div ref="resultsTop" class="scroll-mt-16"></div>

      <div v-if="catalog.visibleCategories.length" role="group" :aria-label="t('catalog.category')" class="-mx-5 flex gap-2 overflow-x-auto px-5 py-1 lg:mx-0 lg:flex-wrap lg:px-0">
        <button
          v-for="cat in [{ id: '', name: t('catalog.allCategories') }, ...catalog.visibleCategories]"
          :key="cat.id"
          type="button"
          class="h-11 shrink-0 cursor-pointer whitespace-nowrap rounded-full border px-4 text-base font-medium transition-colors"
          :class="filters.category === String(cat.id) ? 'border-ink bg-ink text-white' : 'border-line bg-white text-ink hover:border-ink'"
          :aria-pressed="filters.category === String(cat.id)"
          @click="setQuery({ category: String(cat.id) })"
        >
          {{ cat.name }}
          <span v-if="cat.products_count" class="ml-1 tabular-nums opacity-75">{{ cat.products_count }}</span>
        </button>
      </div>

      <div class="flex min-h-12 items-center justify-between gap-3">
        <p aria-live="polite" class="text-base text-muted">
          <template v-if="!firstLoad && !catalog.error">{{ t("catalog.found", { count: catalog.count }) }}</template>
        </p>
        <button v-if="hasFilters && !isEmpty" type="button" class="inline-flex h-11 shrink-0 cursor-pointer items-center gap-1.5 text-base font-semibold text-ink hover:text-brand" @click="resetFilters">
          <X class="w-4 h-4" aria-hidden="true" /> {{ t("catalog.resetFilters") }}
        </button>
      </div>

      <section :aria-label="t('catalog.title')" :aria-busy="catalog.isLoading || catalog.isLoadingMore">
        <div v-if="catalog.error" role="alert" class="flex flex-col items-center gap-5 py-16 text-center">
          <p class="max-w-[44ch] text-lg text-ink">{{ t("catalog.loadError") }}</p>
          <button type="button" class="inline-flex h-12 cursor-pointer items-center gap-2 rounded-md bg-ink px-6 font-semibold text-white hover:bg-body" @click="retry">
            <RotateCcw class="w-5 h-5" aria-hidden="true" /> {{ t("catalog.retry") }}
          </button>
        </div>

        <div v-else-if="isEmpty" class="flex flex-col items-center gap-3 py-14 text-center">
          <PackageSearch class="w-12 h-12 text-muted" :stroke-width="1.5" aria-hidden="true" />
          <h2 class="text-2xl font-semibold text-ink">{{ t("catalog.notFound") }}</h2>
          <p class="max-w-[46ch] text-lg">{{ t("catalog.notFoundHint") }}</p>
          <div class="mt-3 flex flex-wrap justify-center gap-3">
            <a :href="askLink" target="_blank" rel="noopener" class="inline-flex h-12 items-center gap-2 rounded-md bg-wa px-6 font-semibold text-white hover:bg-wa-dark">
              <MessageCircle class="w-5 h-5" aria-hidden="true" /> {{ t("catalog.askWhatsapp") }}
            </a>
            <button v-if="hasFilters" type="button" class="inline-flex h-12 cursor-pointer items-center rounded-md border-[1.5px] border-ink px-6 font-semibold text-ink hover:bg-ink hover:text-white" @click="resetFilters">
              {{ t("catalog.resetFilters") }}
            </button>
          </div>
        </div>

        <ul v-else ref="grid" :class="[gridClass, 'transition-opacity', catalog.isLoading && catalog.items.length && 'opacity-50']">
          <template v-if="firstLoad">
            <li v-for="n in PAGE_SIZE" :key="n" aria-hidden="true"><ProductCardSkeleton /></li>
          </template>
          <li v-for="(product, index) in catalog.items" :key="product.id">
            <ProductCard :product="product" :to="`${prefix}/products/${product.id}`" :eager="index < 4" />
          </li>
          <li v-for="n in appending" :key="`more-${n}`" aria-hidden="true"><ProductCardSkeleton /></li>
        </ul>
      </section>

      <div v-if="catalog.moreError" role="alert" class="mt-8 flex flex-col items-center gap-3 text-center">
        <p class="text-lg text-ink">{{ t("catalog.moreError") }}</p>
        <button type="button" class="inline-flex h-12 cursor-pointer items-center gap-2 rounded-md bg-ink px-6 font-semibold text-white hover:bg-body" @click="showMore">
          <RotateCcw class="w-5 h-5" aria-hidden="true" /> {{ t("catalog.retry") }}
        </button>
      </div>
      <div v-else-if="catalog.hasNext && !catalog.isLoading" class="mt-8 flex justify-center">
        <button type="button" :aria-disabled="catalog.isLoadingMore" class="inline-flex h-12 min-w-56 cursor-pointer items-center justify-center rounded-md border-[1.5px] border-ink px-6 font-semibold text-ink hover:bg-ink hover:text-white" @click="showMore">
          {{ catalog.isLoadingMore ? t("catalog.loading") : t("catalog.showMore") }}
        </button>
      </div>
      <div ref="sentinel" aria-hidden="true" class="h-px"></div>
    </div>
  </main>
  <AppFooter />
</template>
