<script setup>
import { ref, onMounted, computed } from "vue";
import { useI18n } from "vue-i18n";
import {
  Search,
  ShoppingCart,
  TrendingUp,
  Package,
  ChevronDown,
  X,
} from "lucide-vue-next";
import { useProductStore } from "../stores/index";
import Navbar from "@/components/Navbar.vue";
import AppFooter from "@/components/AppFooter.vue";
import api from "../services/api";
import { formatNiceKztFromUsd, formatTenge } from "../services/price";
import { updateSEO } from "../utils/seo";

const { t, locale } = useI18n();
const prefix = computed(() => (locale.value === "ru" ? "" : `/${locale.value}`));
const productStore = useProductStore();

const searchQuery = ref("");
const selectedCategory = ref("");
const sortBy = ref("");
const categories = ref([]);
const exchangeRate = ref(null);

const displayExchangeRate = computed(() => {
  return exchangeRate.value ? Number(exchangeRate.value).toFixed(2) : "...";
});

const search = async () => {
  const params = {};
  if (searchQuery.value) params.search = searchQuery.value;
  if (selectedCategory.value) params.category = selectedCategory.value;
  if (sortBy.value) params.ordering = sortBy.value;
  await productStore.getProducts(params);
};

const resetFilters = async () => {
  searchQuery.value = "";
  selectedCategory.value = "";
  sortBy.value = "";
  await search();
};

onMounted(async () => {
  try {
    const rateResponse = await api.get("/exchange-rate/");
    exchangeRate.value = rateResponse.data.rate;
  } catch (err) {
    console.error("Failed to get exchange rate:", err);
  }

  categories.value = await productStore.getCategories();
  await search();

  updateSEO({
    title: "Каталог оборудования — Звуковые системы, датчики и автоматика | INPAR.KZ",
    description: "Каталог сертифицированного оборудования для системной интеграции, звука и автоматизации в Алматы. Розничные и оптовые поставки в Казахстане от компании INPAR.",
    keywords: "каталог оборудования умный дом, акустика Алматы, датчики BMS, слаботочное оборудование Казахстан, купить акустику, INPAR",
    url: "https://inpar.kz/products"
  });
});

const displayProducts = computed(() => productStore.products || []);

const getProductPriceKzt = (product) => {
  if (!product) return "0";
  return formatNiceKztFromUsd(product.price_usd, exchangeRate.value);
};

const getProductWholesalePriceKzt = (product) => {
  if (!product || product.wholesale_price_usd == null) return null;
  return formatNiceKztFromUsd(product.wholesale_price_usd, exchangeRate.value);
};
</script>

<template>
  <Navbar />
  <div
    class="min-h-screen bg-paper text-[#15171A] pt-32 pb-20 relative overflow-hidden"
  >

    <div class="max-w-7xl mx-auto px-6 lg:px-12 relative">
      <div
        class="mb-16 text-center"
      >
        <div class="inline-flex items-center gap-3 mb-4">
          <div class="h-px w-6 bg-linear-to-r from-transparent to-[#B45309]" />
          <span
            class="text-[#B45309] text-xs tracking-[0.15em] uppercase font-normal"
          >
            {{ t("catalog.badge") }}
          </span>
          <div class="h-px w-6 bg-linear-to-l from-transparent to-[#B45309]" />
        </div>
        <h1 class="text-5xl lg:text-6xl font-bold tracking-tight mb-4">
          {{ t("catalog.title") }}
        </h1>
        <p class="text-[#5B5F66] text-lg font-normal max-w-2xl mx-auto">
          {{ t("catalog.description") }}
        </p>
      </div>

      <div
        class="mb-16"
      >
        <div
          class="bg-[#FFFFFF]/80 border border-[#D9D5CC] backdrop-blur-sm rounded-2xl shadow-xl shadow-black/20 overflow-hidden"
        >
          <div
            class="flex flex-col lg:flex-row lg:items-center gap-4 p-6 border-b border-[#D9D5CC]/70"
          >

            <div class="relative flex-1">
              <Search
                class="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-[#5B5F66] pointer-events-none"
              />
              <input
                v-model="searchQuery"
                type="search"
                :aria-label="t('catalog.search')"
                :placeholder="t('catalog.searchPlaceholder')"
                class="w-full pl-12 pr-32 py-3.5 bg-[#FFFFFF]/60 border border-[#D9D5CC] text-[#15171A] placeholder-[#5B5F66] rounded-xl focus:outline-none focus:border-[#B45309] focus:ring-2 focus:ring-[#B45309]/20 transition-all duration-300 font-normal text-base"
                @keyup.enter="search"
              />
              <button
                @click="search"
                class="absolute right-1.5 top-1/2 -translate-y-1/2 px-5 py-2 bg-[#B45309] hover:bg-[#B45309]/90 text-white text-sm font-medium rounded-lg transition-colors duration-200 active:scale-[0.97]"
              >
                {{ t("catalog.search") }}
              </button>
            </div>
          </div>

          <div class="flex flex-wrap items-center gap-3 p-6">
            <div class="relative group">
              <select
                v-model="selectedCategory"
                :aria-label="t('catalog.category')"
                class="peer appearance-none pl-4 pr-9 py-2.5 bg-[#FFFFFF]/60 border border-[#D9D5CC] text-[#15171A] rounded-full focus:outline-none focus:border-[#B45309] focus:ring-1 focus:ring-[#B45309]/30 transition-all duration-200 font-normal text-sm cursor-pointer hover:border-[#B45309]/40 min-w-[170px]"
                :class="
                  selectedCategory ? 'border-[#B45309]/50 text-[#B45309]' : ''
                "
                @change="search"
              >
                <option value="" class="bg-[#FFFFFF] text-[#15171A]">
                  {{ t("catalog.allCategories") }}
                </option>
                <option
                  v-for="cat in categories"
                  :key="cat.id"
                  :value="cat.id"
                  class="bg-[#FFFFFF] text-[#15171A]"
                >
                  {{ cat.name }}
                </option>
              </select>
              <ChevronDown
                class="absolute right-3.5 top-1/2 -translate-y-1/2 w-3.5 h-3.5 pointer-events-none transition-transform duration-200 peer-focus:rotate-180"
                :class="selectedCategory ? 'text-[#B45309]' : 'text-[#5B5F66]'"
              />
            </div>

            <div class="relative group">
              <select
                v-model="sortBy"
                :aria-label="t('catalog.sorting')"
                class="peer appearance-none pl-4 pr-9 py-2.5 bg-[#FFFFFF]/60 border border-[#D9D5CC] text-[#15171A] rounded-full focus:outline-none focus:border-[#B45309] focus:ring-1 focus:ring-[#B45309]/30 transition-all duration-200 font-normal text-sm cursor-pointer hover:border-[#B45309]/40 min-w-[170px]"
                :class="sortBy ? 'border-[#B45309]/50 text-[#B45309]' : ''"
                @change="search"
              >
                <option value="" class="bg-[#FFFFFF] text-[#15171A]">
                  {{ t("catalog.sortDefault") }}
                </option>
                <option value="price" class="bg-[#FFFFFF] text-[#15171A]">
                  {{ t("catalog.sortPriceAsc") }}
                </option>
                <option value="-price" class="bg-[#FFFFFF] text-[#15171A]">
                  {{ t("catalog.sortPriceDesc") }}
                </option>
                <option value="name" class="bg-[#FFFFFF] text-[#15171A]">
                  {{ t("catalog.sortName") }}
                </option>
                <option value="-created_at" class="bg-[#FFFFFF] text-[#15171A]">
                  {{ t("catalog.sortNew") }}
                </option>
              </select>
              <ChevronDown
                class="absolute right-3.5 top-1/2 -translate-y-1/2 w-3.5 h-3.5 pointer-events-none transition-transform duration-200 peer-focus:rotate-180"
                :class="sortBy ? 'text-[#B45309]' : 'text-[#5B5F66]'"
              />
            </div>

            <button
              v-if="searchQuery || selectedCategory || sortBy"
              @click="resetFilters"
              class="flex items-center gap-1.5 pl-3 pr-4 py-2.5 rounded-full border border-[#D9D5CC] text-[#5B5F66] hover:text-[#15171A] hover:border-[#B45309]/40 text-sm font-normal transition-all duration-200 ml-1"
            >
              <X class="w-3.5 h-3.5" />
              {{ t("catalog.resetFilters", "Сбросить фильтры") }}
            </button>
          </div>
        </div>
      </div>

      <div
        v-if="productStore.isLoading"
        class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6"
      >
        <div
          v-for="n in 8"
          :key="n"
          class="rounded-2xl border border-[#D9D5CC] bg-[#FFFFFF]/40 overflow-hidden"
        >
          <div class="aspect-square bg-[#F4F2ED]/60 animate-pulse" />
          <div class="p-6 space-y-3">
            <div class="h-4 bg-[#F4F2ED]/60 rounded animate-pulse w-3/4" />
            <div class="h-3 bg-[#F4F2ED]/40 rounded animate-pulse w-full" />
            <div
              class="h-10 bg-[#F4F2ED]/40 rounded-xl animate-pulse w-2/3 mt-4"
            />
          </div>
        </div>
      </div>

      <div
        v-else-if="displayProducts.length === 0"
        class="flex items-center justify-center py-24"
      >
        <div class="text-center flex flex-col items-center gap-4">
          <Package class="w-10 h-10 text-[#5B5F66]/40" />
          <p class="text-[#5B5F66] font-normal">{{ t("catalog.notFound") }}</p>
        </div>
      </div>

      <div
        v-else
        class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6"
      >
        <RouterLink
          v-for="(product, index) in displayProducts"
          :key="product.id"
          :to="`${prefix}/products/${product.id}`"
          v-reveal="index % 4"
          class="group relative"
        >
          <div
            class="h-full bg-linear-to-br from-[#FFFFFF]/40 to-[#F4F2ED]/20 border border-[#D9D5CC] backdrop-blur-sm overflow-hidden rounded-2xl transition-all duration-500 ease-out hover:-translate-y-2 hover:scale-[1.015] hover:border-[#B45309]/50 "
          >
            <div class="aspect-square bg-white p-5 flex items-center justify-center overflow-hidden relative">
              <img
                v-if="product.main_image"
                :src="product.main_image"
                :alt="product.name"
                class="max-w-full max-h-full object-contain transition-transform duration-500 ease-out group-hover:scale-105"
              />
              <div
                v-else
                class="w-full h-full flex items-center justify-center text-[#5B5F66]/50 transition-transform duration-500 group-hover:scale-105"
              >
                <ShoppingCart class="w-12 h-12" />
              </div>

              <div
                v-if="product.category_name && product.category_name !== 'Без категории'"
                class="absolute top-4 left-4 px-3 py-1 bg-[#B45309]/20 border border-[#B45309]/50 text-[#B45309] text-xs font-normal tracking-wider rounded-full backdrop-blur-sm"
              >
                {{ product.category_name }}
              </div>

              <!-- Wholesale available badge -->
              <div
                v-if="product.wholesale_price_usd"
                class="absolute top-4 right-4 px-2.5 py-1 bg-[#B45309]/25 border border-[#B45309]/60 text-[#B45309] text-[11px] font-medium tracking-wide rounded-full backdrop-blur-sm flex items-center gap-1 shadow-lg"
              >
                <span>Опт от {{ product.min_wholesale_quantity || 1 }} шт.</span>
              </div>
            </div>

            <div class="p-6">
              <div v-if="product.sku" class="text-sm text-[#5B5F66] font-mono mb-1">
                {{ t("catalog.sku", "Арт:") }} {{ product.sku }}
              </div>

              <h3
                class="text-lg font-semibold tracking-tight mb-2 text-[#15171A] line-clamp-2 group-hover:text-[#B45309] transition-colors duration-300"
              >
                {{ product.name }}
              </h3>

              <p v-if="product.description" class="text-base text-[#5B5F66] mb-4 line-clamp-2">
                {{ product.description }}
              </p>

              <div
                class="rounded-2xl border border-stone-200 bg-stone-50 p-4 backdrop-blur-sm transition-colors duration-300 group-hover:border-[#B45309]/20"
              >
                <!-- Если есть розничная цена -->
                <div v-if="product.price_usd && Number(product.price_usd) > 0" class="flex items-baseline justify-between">
                  <div>
                    <span class="text-sm text-[#5B5F66] block">
                      {{ { ru: "Цена", kz: "Баға", en: "Price" }[locale] }}
                    </span>
                    <p
                      class="text-2xl tracking-tight text-[#B45309] transition-transform duration-300 group-hover:scale-105 origin-left"
                    >
                      {{ formatTenge(getProductPriceKzt(product)) }}
                    </p>
                  </div>
                </div>

                <!-- Если только оптовая цена -->
                <div v-else-if="product.wholesale_price_usd" class="flex items-baseline justify-between">
                  <div>
                    <span class="text-sm text-[#B45309] block font-medium">
                      Опт от {{ product.min_wholesale_quantity || 1 }} шт.
                    </span>
                    <p
                      class="text-2xl tracking-tight text-[#B45309] transition-transform duration-300 group-hover:scale-105 origin-left"
                    >
                      {{ formatTenge(getProductWholesalePriceKzt(product)) }}
                    </p>
                  </div>
                </div>

                <!-- Блок оптовой цены (если есть и розница, и опт) -->
                <div
                  v-if="product.wholesale_price_usd && product.price_usd && Number(product.price_usd) > 0"
                  class="mt-3 pt-3 border-t border-stone-200 flex items-center justify-between text-xs"
                >
                  <span class="text-[#B45309] font-normal flex items-center gap-1.5">
                    <span class="w-1.5 h-1.5 rounded-full bg-[#B45309] animate-pulse"></span>
                    {{ t("catalog.wholesalePriceFrom", { qty: product.min_wholesale_quantity || 1 }) }}
                  </span>
                  <div class="text-right">
                    <span class="font-medium text-[#15171A]">
                      {{ formatTenge(getProductWholesalePriceKzt(product)) }}
                    </span>
                  </div>
                </div>
              </div>

              <div
                v-if="product.stock_quantity > 0"
                class="text-sm text-[#0E7A3E] mt-3 flex items-center gap-1.5"
              >
                <span
                  class="w-1.5 h-1.5 rounded-full bg-[#B45309] animate-pulse"
                />
                {{ t("catalog.inStock") }} {{ product.stock_quantity }} {{ t("catalog.pieces", "шт.") }}
              </div>
              <div
                v-else
                class="text-sm text-[#5B5F66] mt-3"
              >
                {{ t("catalog.outOfStock") }}
              </div>
            </div>
          </div>
        </RouterLink>
      </div>
    </div>
  </div>
  <AppFooter />
</template>
