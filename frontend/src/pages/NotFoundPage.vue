<script setup>
import { computed, onMounted, onBeforeUnmount } from "vue";
import { useI18n } from "vue-i18n";
import Navbar from "../components/Navbar.vue";
import AppFooter from "../components/AppFooter.vue";

const { locale } = useI18n();
const prefix = computed(() => (locale.value === "ru" ? "" : `/${locale.value}`));
const copy = {
  ru: { title: "Страница не найдена", text: "Возможно, ссылка устарела или в адресе опечатка.", home: "На главную", catalog: "В каталог" },
  kz: { title: "Бет табылмады", text: "Сілтеме ескірген немесе мекенжайда қате болуы мүмкін.", home: "Басты бетке", catalog: "Каталогқа" },
  en: { title: "Page not found", text: "The link may be out of date, or there is a typo in the address.", home: "Home page", catalog: "Catalog" },
};
const c = computed(() => copy[locale.value] || copy.ru);

onMounted(() => {
  document.title = `404 — ${c.value.title} | INPAR.KZ`;
  // Soft 404 in an SPA: keep search engines from indexing it.
  document.querySelector('meta[name="robots"]')?.setAttribute("content", "noindex");
});
onBeforeUnmount(() => document.querySelector('meta[name="robots"]')?.setAttribute("content", "index, follow"));
</script>

<template>
  <div class="min-h-screen flex flex-col bg-paper">
    <Navbar />
    <main id="main" class="flex-1 max-w-[1320px] w-full mx-auto px-5 lg:px-16 pt-40 pb-24">
      <p class="mb-3 text-lg font-semibold text-brand">404</p>
      <h1 class="mb-4 text-4xl md:text-5xl font-semibold tracking-tight text-ink">{{ c.title }}</h1>
      <p class="mb-8 text-lg max-w-[50ch]">{{ c.text }}</p>
      <div class="flex flex-wrap gap-3">
        <router-link :to="prefix || '/'" class="inline-flex items-center h-14 px-6 rounded-md bg-ink text-white text-lg font-semibold hover:bg-black">{{ c.home }}</router-link>
        <router-link :to="`${prefix}/products`" class="inline-flex items-center h-14 px-6 rounded-md border-[1.5px] border-ink text-ink text-lg font-semibold hover:bg-ink hover:text-white">{{ c.catalog }}</router-link>
      </div>
    </main>
    <AppFooter />
  </div>
</template>
