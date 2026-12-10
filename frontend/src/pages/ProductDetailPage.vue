<script setup>
import { ref, computed, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import { useProductStore } from "../stores/index";
import { useI18n } from "vue-i18n";
import { ArrowLeft, ShoppingCart, Tag, MessageCircle, Phone } from "lucide-vue-next";
import ContactSection from "../components/ContactSection.vue";
import AppFooter from "../components/AppFooter.vue";
import { PHONE, WHATSAPP_DISPLAY } from "../utils/whatsapp";
import Navbar from "../components/Navbar.vue";
import api from "../services/api";
import { formatNiceKztPrice, calculateKztFromUsd, formatTenge } from "../services/price";
import { updateSEO } from "../utils/seo";

const route = useRoute();
const router = useRouter();
const productStore = useProductStore();
const { t, locale } = useI18n();
const prefix = computed(() => (locale.value === "ru" ? "" : `/${locale.value}`));

const exchangeRate = ref(460);
const WHATSAPP_PHONE = "77019954217";

// Локальный флаг готовности страницы — ждём оба запроса
const isPageReady = ref(false);

onMounted(async () => {
  // Fetch курса и товара идут параллельно
  const rateRequest = api
    .get("/exchange-rate/")
    .then((res) => {
      exchangeRate.value = res.data.rate;
    })
    .catch((err) => {
      console.error("Failed to get exchange rate:", err);
    });

  const productRequest = productStore.getProduct(route.params.id);

  // Ждём оба запроса
  await Promise.all([rateRequest, productRequest]);

  isPageReady.value = true;

  if (product.value) {
    const p = product.value;
    const title = `${p.name} — Купить в Алматы, цена, характеристики | INPAR.KZ`;
    const desc = p.description ? `${p.description.slice(0, 150)}...` : `Купить ${p.name} в Алматы по цене ${formatTenge(productPriceKzt.value)}. Поставки, гарантия, монтаж от компании INPAR.`;
    const img = p.main_image || "https://inpar.kz/assets/sticker-CGlHhmMq.png";

    updateSEO({
      title,
      description: desc,
      keywords: `${p.name}, купить ${p.name}, ${p.sku || ''}, звуковое оборудование Алматы, автоматизация Казахстан`,
      image: img,
      url: window.location.href,
      jsonLd: [
        {
          "@context": "https://schema.org/",
          "@type": "Product",
          "name": p.name,
          "image": [img],
          "description": p.description || p.name,
          "sku": p.sku || `INPAR-${p.id}`,
          "offers": {
            "@type": "Offer",
            "url": window.location.href,
            "priceCurrency": "KZT",
            "price": String(productPriceKzt.value).replace(/[^0-9]/g, ""),
            "availability": "https://schema.org/InStock",
            "seller": {
              "@type": "Organization",
              "name": "INPAR.KZ"
            }
          }
        },
        {
          "@context": "https://schema.org",
          "@type": "BreadcrumbList",
          "itemListElement": [
            { "@type": "ListItem", "position": 1, "name": "Главная", "item": "https://inpar.kz/" },
            { "@type": "ListItem", "position": 2, "name": "Каталог", "item": "https://inpar.kz/products" },
            { "@type": "ListItem", "position": 3, "name": p.name, "item": window.location.href }
          ]
        }
      ]
    });
  }
});

const product = computed(() => productStore.currentProduct);

const productPriceKzt = computed(() => {
  const p = product.value;
  if (!p) return "0";
  const rawPrice = p.price_kzt
    ? Number(p.price_kzt)
    : calculateKztFromUsd(p.price_usd, exchangeRate.value);
  return formatNiceKztPrice(rawPrice);
});

const productWholesalePriceKzt = computed(() => {
  const p = product.value;
  if (!p || p.wholesale_price_usd == null) return null;
  const rawPrice = p.wholesale_price_kzt
    ? Number(p.wholesale_price_kzt)
    : calculateKztFromUsd(p.wholesale_price_usd, exchangeRate.value);
  return formatNiceKztPrice(rawPrice);
});

const whatsappLink = computed(() => {
  const current = product.value;
  if (!current) return "#";

  let priceInfo = "";
  if (current.price_usd && Number(current.price_usd) > 0) {
    priceInfo = `${formatTenge(productPriceKzt.value)}`;
    if (productWholesalePriceKzt.value) {
      priceInfo += ` | Опт от ${current.min_wholesale_quantity || 1} шт.: ${formatTenge(productWholesalePriceKzt.value)}`;
    }
  } else if (productWholesalePriceKzt.value) {
    priceInfo = `Опт от ${current.min_wholesale_quantity || 1} шт.: ${formatTenge(productWholesalePriceKzt.value)}`;
  } else {
    priceInfo = `${formatTenge(productPriceKzt.value)}`;
  }

  const message = t("catalog.whatsappMessage", {
    name: current.name,
    price: priceInfo,
    url: window.location.href,
  });

  return `https://wa.me/${WHATSAPP_PHONE}?text=${encodeURIComponent(message)}`;
});

const relatedServices = computed(() => {
  if (!product.value) return [];
  const name = (product.value.name || "").toLowerCase();
  const sku = (product.value.sku || "").toLowerCase();
  const text = `${name} ${sku}`;
  const list = [];
  if (text.includes("obt") || text.includes("колонк") || text.includes("динамик") || text.includes("усилител") || text.includes("акустик")) {
    list.push(
      { slug: "sound-and-light", title: "Профессиональный звук и свет" },
      { slug: "fire-safety", title: "Системы оповещения СОУЭ" },
      { slug: "low-voltage-systems", title: "Слаботочные системы" }
    );
  } else if (text.includes("lunatek") || text.includes("инвертор") || text.includes("стабилизатор") || text.includes("sunark") || text.includes("аккум") || text.includes("батаре")) {
    list.push(
      { slug: "electrical-cabinets", title: "Электрошкафы и системы бесперебойного питания" },
      { slug: "mcc-cabinets", title: "Шкафы управления MCC" },
      { slug: "system-integration", title: "Комплексная системная интеграция" }
    );
  } else if (text.includes("dahua") || text.includes("dhi") || text.includes("контроллер") || text.includes("face") || text.includes("sprut") || text.includes("замок") || text.includes("кнопка")) {
    list.push(
      { slug: "cctv-access-control", title: "СКУД и Видеонаблюдение" },
      { slug: "low-voltage-systems", title: "Слаботочные системы под ключ" },
      { slug: "smart-home-knx", title: "Умный дом KNX" }
    );
  } else if (text.includes("temco") || text.includes("датчик") || text.includes("wts") || text.includes("dts") || text.includes("psn")) {
    list.push(
      { slug: "ddc-automation", title: "Шкафы автоматики ОВиК DDC" },
      { slug: "bms-dispatching", title: "Диспетчеризация зданий BMS" },
      { slug: "industrial-automation", title: "Индустриальная автоматизация" }
    );
  } else if (text.includes("шкаф") || text.includes("щит")) {
    list.push(
      { slug: "electrical-cabinets", title: "Электрические шкафы ВРУ и ГРЩ" },
      { slug: "mcc-cabinets", title: "Шкафы управления двигателями MCC" },
      { slug: "ddc-automation", title: "Шкафы автоматики DDC" }
    );
  } else {
    list.push(
      { slug: "low-voltage-systems", title: "Слаботочные системы" },
      { slug: "electrical-cabinets", title: "Электрощитовое производство" },
      { slug: "system-integration", title: "Системная интеграция" }
    );
  }
  return list;
});
</script>

<template>
  <div class="min-h-screen bg-paper text-ink">
    <Navbar />

    <div class="max-w-7xl mx-auto px-6 lg:px-12 pt-36 pb-20">
      <!-- Показываем загрузку пока НЕ готовы оба запроса -->
      <div v-if="!isPageReady" class="flex items-center justify-center py-32">
        <p class="text-[#5B5F66] font-normal">{{ t("catalog.loading") }}</p>
      </div>

      <div
        v-else-if="!product"
        class="flex flex-col items-center justify-center py-32 gap-4"
      >
        <p class="text-[#5B5F66] font-normal">{{ t("catalog.notFound") }}</p>
        <button
          @click="router.push(`${prefix}/products`)"
          class="text-sm text-[#B45309] hover:text-[#B45309] transition-colors font-normal"
        >
          ← {{ t("catalog.backToCatalog", "Вернуться в каталог") }}
        </button>
      </div>

      <div v-else>
        <button
          @click="router.push(`${prefix}/products`)"
          class="flex items-center gap-2 text-sm text-[#5B5F66] hover:text-[#15171A] transition-colors duration-200 mb-12 font-normal"
        >
          <ArrowLeft class="w-4 h-4" :stroke-width="1.5" />
          {{ t("catalog.title") }}
        </button>

        <div class="grid grid-cols-1 lg:grid-cols-2 gap-16">
          <div
            class="aspect-square bg-white border border-[#D9D5CC] rounded-2xl p-6 flex items-center justify-center overflow-hidden shadow-2xl"
          >
            <img
              v-if="product.main_image"
              :src="product.main_image"
              :alt="product.name"
              class="max-w-full max-h-full object-contain transition-transform duration-300 hover:scale-105"
            />
            <div
              v-else
              class="w-full h-full flex items-center justify-center text-[#5B5F66]/30"
            >
              <ShoppingCart class="w-16 h-16" :stroke-width="1" />
            </div>
          </div>

          <div class="flex flex-col justify-center">
            <!-- Badges: Category, SKU, Wholesale -->
            <div class="flex flex-wrap items-center gap-3 mb-6">
              <div
                v-if="product.category_name && product.category_name !== 'Без категории'"
                class="flex items-center gap-1.5 px-3 py-1 bg-[#B45309]/15 border border-[#B45309]/40 text-[#B45309] text-xs font-normal tracking-wider rounded-full"
              >
                <Tag class="w-3.5 h-3.5" :stroke-width="1.5" />
                <span>{{ product.category_name }}</span>
              </div>

              <div
                v-if="product.sku"
                class="px-3 py-1 bg-[#FFFFFF] border border-[#D9D5CC] text-[#5B5F66] text-xs font-mono rounded-full"
              >
                Арт: {{ product.sku }}
              </div>

              <div
                v-if="product.wholesale_price_usd"
                class="px-3 py-1 bg-[#B45309]/15 border border-[#B45309]/50 text-[#B45309] text-xs font-medium tracking-wide rounded-full flex items-center gap-1.5"
              >
                <span class="w-1.5 h-1.5 rounded-full bg-[#B45309] animate-pulse"></span>
                <span>Доступен опт</span>
              </div>
            </div>

            <h1
              class="text-4xl lg:text-5xl font-semibold tracking-tight text-[#15171A] mb-6"
            >
              {{ product.name }}
            </h1>

            <p
              v-if="product.description" class="text-body text-lg leading-relaxed mb-8"
            >
              {{ product.description }}
            </p>

            <!-- Розничная цена (если есть) -->
            <div v-if="product.price_usd && Number(product.price_usd) > 0" class="mb-4">
              <span class="text-base text-muted block mb-1">
                Розничная цена
              </span>
              <div class="flex items-baseline gap-3">
                <div class="flex items-baseline gap-1">
                  <span class="text-4xl font-semibold text-ink">
                    {{ formatTenge(productPriceKzt) }}
                  </span>
                </div>
              </div>
            </div>

            <!-- Блок оптовой цены (если есть) -->
            <div
              v-if="product.wholesale_price_usd"
              class="mb-6 p-4 rounded-xl border border-[#B45309]/40 bg-[#B45309]/10 flex flex-col sm:flex-row sm:items-center justify-between gap-3 shadow-lg shadow-[#B45309]/5"
            >
              <div>
                <div class="flex items-center gap-2">
                  <span class="w-2 h-2 rounded-full bg-[#B45309] animate-pulse"></span>
                  <span class="text-base text-brand-dark font-semibold">
                    Оптовая цена
                  </span>
                </div>
                <p class="text-xs text-[#5B5F66] mt-1 font-normal">
                  При заказе от <strong class="text-[#15171A]">{{ product.min_wholesale_quantity || 1 }} шт.</strong>
                </p>
              </div>
              <div class="text-left sm:text-right">
                <div class="text-2xl font-normal text-[#15171A]">
                  {{ formatTenge(productWholesalePriceKzt) }}
                </div>
                <div class="text-sm text-muted">{{ t("catalog.pieces", "шт.") }}</div>
              </div>
            </div>

            <!-- Наличие на складе (всего) -->
            <div class="mb-8">
              <div
                v-if="product.stock_quantity > 0"
                class="flex items-center gap-2 text-sm text-[#B45309] font-normal"
              >
                <span class="w-2 h-2 rounded-full bg-[#B45309] animate-pulse"></span>
                <span>{{ t("catalog.totalStock", "В наличии на складе:") }} <strong>{{ product.stock_quantity }} {{ t("catalog.pieces", "шт.") }}</strong></span>
              </div>
              <div v-else class="flex items-center gap-2 text-sm text-[#5B5F66]/60 font-normal">
                <span class="w-2 h-2 rounded-full bg-[#5B5F66]/40"></span>
                <span>{{ t("catalog.outOfStock") }}</span>
              </div>
            </div>

            <a
              :href="whatsappLink"
              target="_blank"
              rel="noopener noreferrer"
              class="group inline-flex items-center justify-center gap-2.5 w-full sm:w-fit px-8 py-3.5 bg-[#0E7A3E] hover:bg-[#0A5E2F] text-[#FFFFFF] font-medium rounded-lg transition-all duration-200 active:scale-[0.98] mb-10"
            >
              <MessageCircle
                class="w-5 h-5 transition-transform duration-200 group-hover:scale-110"
                :stroke-width="2"
              />
              {{ t("catalog.contactWhatsapp", "Связаться в WhatsApp") }}
            </a>
            <div class="flex flex-wrap gap-3 -mt-6 mb-10">
              <a href="#contact" class="inline-flex items-center h-12 px-6 rounded-lg border-[1.5px] border-ink text-ink font-semibold hover:bg-ink hover:text-white transition-colors">
                {{ { ru: "Запросить цену на объём", kz: "Көлемге баға сұрау", en: "Request a volume price" }[locale] }}
              </a>
              <a :href="`tel:${PHONE}`" class="inline-flex items-center gap-2 h-12 px-4 text-ink font-semibold hover:text-brand">
                <Phone class="w-5 h-5" aria-hidden="true" /> {{ WHATSAPP_DISPLAY }}
              </a>
            </div>

            <div class="h-px bg-[#D9D5CC] mb-10" />

            <div v-if="product.characteristics?.length" class="space-y-3">
              <p
                class="text-base text-ink font-semibold mb-4"
              >
                {{ t("catalog.characteristics", "Характеристики") }}
              </p>
              <div
                v-for="char in product.characteristics"
                :key="char.id"
                class="flex justify-between items-center py-3 border-b border-[#D9D5CC]/50"
              >
                <span class="text-base text-muted">{{
                  char.name
                }}</span>
                <span class="text-base text-ink font-medium">{{
                  char.value
                }}</span>
              </div>
            </div>

            <!-- Применяется в инженерных решениях (Семантическая перелинковка) -->
            <div v-if="relatedServices.length" class="mt-8 pt-8 border-t border-[#D9D5CC]">
              <p class="text-base text-ink font-semibold mb-3">
                Применяется в инженерных решениях
              </p>
              <div class="flex flex-wrap gap-2">
                <router-link
                  v-for="s in relatedServices"
                  :key="s.slug"
                  :to="`${prefix}/services/${s.slug}`"
                  class="px-3.5 py-1.5 rounded-lg border border-[#D9D5CC] hover:border-[#B45309] bg-[#FFFFFF] hover:bg-[#F4F2ED] text-xs text-[#B45309] transition-all flex items-center gap-1.5"
                >
                  <span>{{ s.title }}</span>
                  <span>→</span>
                </router-link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <ContactSection />
    <AppFooter />
  </div>
</template>
