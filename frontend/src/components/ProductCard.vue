<script setup>
import { computed } from "vue";
import { useI18n } from "vue-i18n";
import ImageWithFallback from "./ImageWithFallback.vue";
import { productPrices } from "../services/price";

const props = defineProps({
  product: { type: Object, required: true },
  to: { type: [String, Object], required: true },
  eager: { type: Boolean, default: false },
  heading: { type: String, default: "h2" },
});

const { t } = useI18n();
const prices = computed(() => productPrices(props.product));
</script>

<template>
  <!-- ProductCardSkeleton repeats these sizes: change both together. -->
  <RouterLink :to="to" class="group flex h-full flex-col overflow-hidden rounded-lg border border-line bg-white transition-colors hover:border-ink scroll-mt-16">
    <div class="aspect-square w-full border-b border-line p-3 sm:p-4">
      <ImageWithFallback
        :src="product.main_image || ''"
        alt=""
        width="512"
        height="512"
        :loading="eager ? 'eager' : 'lazy'"
        decoding="async"
        class="h-full w-full object-contain"
      />
    </div>
    <div class="flex flex-1 flex-col p-3 sm:p-4">
      <component :is="heading" class="mb-2 min-h-12 text-[17px] leading-6 font-medium text-ink line-clamp-3 sm:line-clamp-2 wrap-anywhere group-hover:text-brand">
        {{ product.name }}
      </component>
      <div class="mt-auto">
        <p v-if="prices.retail || prices.wholesale" class="text-[21px] sm:text-2xl leading-8 font-bold tracking-[-0.01em] text-ink">
          {{ prices.retail || prices.wholesale }}
        </p>
        <p v-else class="text-[17px] leading-8 font-semibold text-ink">{{ t("catalog.priceOnRequest") }}</p>
        <p v-if="prices.wholesale" class="text-[15px] leading-5 text-body">
          {{ t("catalog.wholesaleFrom", { qty: prices.minQty }) }}<template v-if="prices.retail">: <span class="font-semibold whitespace-nowrap">{{ prices.wholesale }}</span></template>
        </p>
        <p class="mt-1 text-[15px] leading-5" :class="product.stock_quantity > 0 ? 'text-wa' : 'text-muted'">
          {{ product.stock_quantity > 0 ? t("catalog.inStockQty", { qty: product.stock_quantity }) : t("catalog.outOfStock") }}
        </p>
      </div>
    </div>
  </RouterLink>
</template>
