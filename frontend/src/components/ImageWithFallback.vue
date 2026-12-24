<script setup>
import { ref, watch } from "vue";
import { ImageOff } from "lucide-vue-next";

// Other attributes (width, height, loading, decoding, class) go to the image.
defineOptions({ inheritAttrs: false });

const props = defineProps({
  src: { type: String, default: "" },
  alt: { type: String, required: true },
});

const hasError = ref(false);
watch(() => props.src, () => (hasError.value = false));
</script>

<template>
  <!-- $attrs first, so loading="lazy" is set before src starts a request. -->
  <img v-if="src && !hasError" v-bind="$attrs" :alt="alt" :src="src" @error="hasError = true" />
  <div
    v-else
    :class="['flex items-center justify-center rounded-md bg-soft text-muted', $attrs.class]"
    :role="alt ? 'img' : undefined"
    :aria-label="alt || undefined"
    :aria-hidden="alt ? undefined : 'true'"
  >
    <ImageOff class="w-10 h-10" :stroke-width="1.5" aria-hidden="true" />
  </div>
</template>
