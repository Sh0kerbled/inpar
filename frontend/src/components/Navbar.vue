<script setup>
import { ref, computed, watch, onMounted, onBeforeUnmount } from "vue";
import { useI18n } from "vue-i18n";
import { useRoute } from "vue-router";
import { MessageCircle, Phone, Menu, X } from "lucide-vue-next";
import { waLink, PHONE, WHATSAPP_DISPLAY } from "../utils/whatsapp";

// A page with its own bottom bar on phones turns this one off.
defineProps({ contactBar: { type: Boolean, default: true } });

const route = useRoute();
const { t, locale } = useI18n();
const menuOpen = ref(false);

const prefix = computed(() => (locale.value === "ru" ? "" : `/${locale.value}`));
const homeLink = computed(() => prefix.value || "/");

const navLinks = computed(() => [
  { label: t("nav.services"), to: `${homeLink.value}#services` },
  { label: { ru: "Объекты", kz: "Нысандар", en: "Projects" }[locale.value], to: `${prefix.value}/projects` },
  { label: { ru: "Производство", kz: "Өндіріс", en: "Workshop" }[locale.value], to: `${homeLink.value}#production` },
  { label: t("nav.catalog"), to: `${prefix.value}/products` },
  { label: t("nav.contact"), to: `${homeLink.value}#contact` },
]);

const waLabel = computed(() => ({ ru: "Оставить заявку", kz: "Өтінім қалдыру", en: "Send a request" })[locale.value]);
const callLabel = computed(() => ({ ru: "Позвонить", kz: "Қоңырау", en: "Call" })[locale.value]);
const menuLabel = computed(() => ({ ru: "Меню", kz: "Мәзір", en: "Menu" })[locale.value]);

const getLangLink = (lang) => {
  const cleanPath = route.path.replace(/^\/(kz|en)/, "") || "/";
  const path = lang === "ru" ? cleanPath : `/${lang}${cleanPath === "/" ? "" : cleanPath}`;
  return { path, query: route.query }; // keeps catalog filters across languages
};

const setLocale = (lang) => {
  locale.value = lang;
  localStorage.setItem("user-locale", lang);
};

watch(locale, (l) => (document.documentElement.lang = l === "kz" ? "kk" : l), { immediate: true });
watch(() => route.fullPath, () => (menuOpen.value = false));
const onKey = (e) => e.key === "Escape" && (menuOpen.value = false);

// Hide on scroll down, slide back on scroll up. Small moves are ignored so it doesn't flicker.
const hidden = ref(false);
let lastY = 0;
const onScroll = () => {
  const y = window.scrollY;
  if (y < 80) hidden.value = false;
  else if (Math.abs(y - lastY) > 8) hidden.value = y > lastY;
  else return;
  lastY = y;
};
// Lets sticky toolbars below follow the bar.
const root = document.documentElement;
watch(() => hidden.value && !menuOpen.value, (away) => root.toggleAttribute("data-nav-hidden", away));
onBeforeUnmount(() => root.removeAttribute("data-nav-hidden"));
// Keyboard users tabbing into the bar should always see it.
const onFocusIn = () => (hidden.value = false);

onMounted(() => {
  window.addEventListener("keydown", onKey);
  window.addEventListener("scroll", onScroll, { passive: true });
});
onBeforeUnmount(() => {
  window.removeEventListener("keydown", onKey);
  window.removeEventListener("scroll", onScroll);
});

const langs = ["ru", "kz", "en"];
</script>

<template>
  <header
    :class="[
      'fixed top-0 inset-x-0 z-50 bg-ink text-white border-b border-white/10 transition-transform duration-300 ease-[cubic-bezier(0.22,1,0.36,1)]',
      hidden && !menuOpen && '-translate-y-full',
    ]"
    @focusin="onFocusIn"
  >
    <div class="max-w-[1320px] mx-auto h-[72px] px-5 lg:px-16 flex items-center gap-6">
      <router-link :to="homeLink" class="text-[26px] font-bold tracking-[-0.02em] text-white shrink-0">
        INPAR<span class="text-amber">.kz</span>
      </router-link>

      <nav class="hidden xl:flex items-center gap-1 ml-4" aria-label="Main">
        <router-link
          v-for="link in navLinks"
          :key="link.to"
          :to="link.to"
          class="whitespace-nowrap px-3 py-2 rounded-md text-[17px] font-medium text-white/90 hover:text-white hover:bg-white/10 transition-colors"
        >
          {{ link.label }}
        </router-link>
      </nav>

      <div class="ml-auto flex items-center gap-3">
        <a
          :href="`tel:${PHONE}`"
          class="hidden 2xl:inline-flex items-center gap-2 whitespace-nowrap text-[17px] font-semibold text-white hover:text-amber"
        >
          <Phone class="w-5 h-5" aria-hidden="true" />
          {{ WHATSAPP_DISPLAY }}
        </a>

        <div class="hidden xl:flex items-center">
          <router-link
            v-for="lang in langs"
            :key="lang"
            :to="getLangLink(lang)"
            @click="setLocale(lang)"
            :aria-current="locale === lang ? 'true' : undefined"
            :class="[
              'px-2.5 py-2.5 text-base font-semibold uppercase border-b-2',
              locale === lang ? 'border-white text-white' : 'border-transparent text-white/70 hover:text-white',
            ]"
          >
            {{ lang }}
          </router-link>
        </div>

        <a
          :href="`${homeLink}#contact`"
          class="hidden md:inline-flex whitespace-nowrap items-center gap-2 h-11 px-5 rounded-md bg-amber hover:bg-[#f7b87a] text-ink font-semibold text-base transition-colors"
        >
          {{ waLabel }}
        </a>

        <button
          type="button"
          class="xl:hidden inline-flex items-center justify-center w-11 h-11 rounded-md border border-white/30 text-white"
          :aria-label="menuLabel"
          :aria-expanded="menuOpen"
          aria-controls="mobile-menu"
          @click="menuOpen = !menuOpen"
        >
          <X v-if="menuOpen" class="w-6 h-6" aria-hidden="true" />
          <Menu v-else class="w-6 h-6" aria-hidden="true" />
        </button>
      </div>
    </div>

    <div v-if="menuOpen" id="mobile-menu" class="xl:hidden bg-ink border-t border-white/10 max-h-[calc(100svh-72px)] overflow-y-auto">
      <nav class="max-w-7xl mx-auto px-5 py-3 flex flex-col" aria-label="Mobile">
        <router-link
          v-for="link in navLinks"
          :key="link.to"
          :to="link.to"
          class="py-3.5 text-lg font-medium text-white border-b border-white/10"
          @click="menuOpen = false"
        >
          {{ link.label }}
        </router-link>
        <a :href="`tel:${PHONE}`" class="py-3.5 text-lg font-semibold text-amber inline-flex items-center gap-2">
          <Phone class="w-5 h-5" aria-hidden="true" /> {{ WHATSAPP_DISPLAY }}
        </a>
        <div class="flex gap-2 py-3">
          <router-link
            v-for="lang in langs"
            :key="lang"
            :to="getLangLink(lang)"
            @click="setLocale(lang); menuOpen = false"
            :class="[
              'min-w-12 h-11 inline-flex items-center justify-center rounded-lg border text-base font-semibold uppercase',
              locale === lang ? 'bg-white text-ink border-white' : 'border-white/30 text-white',
            ]"
          >
            {{ lang }}
          </router-link>
        </div>
      </nav>
    </div>
  </header>

  <!-- Phones: the two ways to reach a manager stay under the thumb on every page. -->
  <div v-if="contactBar" class="lg:hidden fixed bottom-0 inset-x-0 z-50 bg-white border-t border-line px-3 py-2.5 grid grid-cols-[auto_1fr] gap-2.5 pb-[max(0.625rem,env(safe-area-inset-bottom))]">
    <a
      :href="`tel:${PHONE}`"
      class="inline-flex items-center justify-center gap-2 h-12 px-5 rounded-xl border-2 border-line text-ink font-semibold bg-white"
    >
      <Phone class="w-5 h-5" aria-hidden="true" />
      {{ callLabel }}
    </a>
    <a
      :href="waLink(locale)"
      target="_blank"
      rel="noopener"
      class="inline-flex items-center justify-center gap-2 h-12 rounded-xl bg-wa text-white font-semibold"
    >
      <MessageCircle class="w-5 h-5" aria-hidden="true" />
      WhatsApp
    </a>
  </div>
</template>
