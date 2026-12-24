<script setup>
import { ref, watch } from "vue";
import { useI18n } from "vue-i18n";
import ImageWithFallback from "./ImageWithFallback.vue";

const props = defineProps({
  images: { type: Array, required: true },
  name: { type: String, required: true },
});

const { t } = useI18n();
const selected = ref(0);
watch(() => props.images, () => (selected.value = 0));
</script>

<template>
  <div>
    <div class="mx-auto aspect-square w-full max-w-[560px] rounded-lg border border-line bg-white p-4 sm:p-6 lg:max-w-[min(560px,max(320px,calc(100svh-260px)))]">
      <ImageWithFallback
        :src="images[selected] || ''"
        :alt="name"
        width="512"
        height="512"
        fetchpriority="high"
        decoding="async"
        class="h-full w-full object-contain"
      />
    </div>
    <ul v-if="images.length > 1" :aria-label="t('catalog.photos')" class="mt-3 flex flex-wrap justify-center gap-2">
      <li v-for="(src, i) in images" :key="src">
        <button
          type="button"
          class="block h-16 w-16 rounded-md border-2 bg-white p-1 cursor-pointer"
          :class="i === selected ? 'border-ink' : 'border-line hover:border-muted'"
          :aria-label="t('catalog.photo', { n: i + 1, total: images.length })"
          :aria-pressed="i === selected"
          @click="selected = i"
        >
          <ImageWithFallback :src="src" alt="" width="64" height="64" loading="lazy" decoding="async" class="h-full w-full object-contain" />
        </button>
      </li>
    </ul>
  </div>
</template>
