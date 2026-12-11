<script setup>
import { computed } from "vue";
import { useI18n } from "vue-i18n";
import { waLink, WHATSAPP_DISPLAY, PHONE } from "../utils/whatsapp";

const { locale } = useI18n();
const year = new Date().getFullYear();
const prefix = computed(() => (locale.value === "ru" ? "" : `/${locale.value}`));
const home = computed(() => prefix.value || "/");

const copy = {
  ru: {
    about: "Слаботочные системы, автоматизация зданий и собственное производство электрощитов. Алматы, с 2014 года.",
    services: "Услуги", company: "Компания", contacts: "Контакты",
    svc: [["Пожарная сигнализация", "fire-safety"], ["Видеонаблюдение и СКУД", "cctv-access-control"], ["Умный дом KNX", "smart-home-knx"], ["Диспетчеризация BMS", "bms-dispatching"], ["Электрощиты", "electrical-cabinets"], ["Шкафы MCC", "mcc-cabinets"]],
    co: [["Объекты", "/projects"], ["Производство", "#production"], ["Каталог", "/products"], ["Контакты", "#contact"]],
    addr: "Алматы, ЖК «Сарыарка», 1-й мкр, 68/4", hours: "Пн–Пт, 09:00–18:00",
  },
  kz: {
    about: "Әлсіз токты жүйелер, ғимарат автоматикасы және электр қалқандарын өз өндірісі. Алматы, 2014 жылдан.",
    services: "Қызметтер", company: "Компания", contacts: "Байланыс",
    svc: [["Өрт дабылы", "fire-safety"], ["Бейнебақылау және СКУД", "cctv-access-control"], ["KNX ақылды үй", "smart-home-knx"], ["BMS диспетчерлеу", "bms-dispatching"], ["Электр қалқандары", "electrical-cabinets"], ["MCC шкафтары", "mcc-cabinets"]],
    co: [["Нысандар", "/projects"], ["Өндіріс", "#production"], ["Каталог", "/products"], ["Байланыс", "#contact"]],
    addr: "Алматы, «Сарыарка» ТК, 1-ші ш/а, 68/4", hours: "Дс–Жм, 09:00–18:00",
  },
  en: {
    about: "Low-voltage systems, building automation and our own electrical panel workshop. Almaty, since 2014.",
    services: "Services", company: "Company", contacts: "Contacts",
    svc: [["Fire alarm", "fire-safety"], ["CCTV and access control", "cctv-access-control"], ["KNX smart home", "smart-home-knx"], ["BMS dispatching", "bms-dispatching"], ["Electrical panels", "electrical-cabinets"], ["MCC cabinets", "mcc-cabinets"]],
    co: [["Projects", "/projects"], ["Workshop", "#production"], ["Catalog", "/products"], ["Contacts", "#contact"]],
    addr: "Almaty, Saryarka residential complex, 1st microdistrict, 68/4", hours: "Mon–Fri, 09:00–18:00",
  },
};
const c = computed(() => copy[locale.value] || copy.ru);
const coLink = (to) => (to.startsWith("#") ? `${home.value}${to}` : `${prefix.value}${to}`);
</script>

<template>
  <footer class="bg-ink text-[#cfcac0]">
    <div class="max-w-[1320px] mx-auto px-5 lg:px-16 pt-16 pb-10 grid gap-10 sm:grid-cols-2 lg:grid-cols-[1.4fr_1fr_1fr_1.2fr]">
      <div>
        <p class="mb-3 text-[26px] font-bold tracking-[-0.02em] text-white">INPAR<span class="text-amber">.kz</span></p>
        <p class="mb-5 text-base max-w-[36ch]">{{ c.about }}</p>
        <a :href="waLink(locale)" target="_blank" rel="noopener" class="text-lg font-semibold text-white underline underline-offset-4 hover:text-amber">WhatsApp {{ WHATSAPP_DISPLAY }}</a>
      </div>
      <nav :aria-label="c.services">
        <p class="mb-4 text-base font-semibold text-white">{{ c.services }}</p>
        <ul class="flex flex-col gap-1 text-base">
          <li v-for="[label, slug] in c.svc" :key="slug"><router-link :to="`${prefix}/services/${slug}`" class="inline-block py-1 hover:text-white">{{ label }}</router-link></li>
        </ul>
      </nav>
      <nav :aria-label="c.company">
        <p class="mb-4 text-base font-semibold text-white">{{ c.company }}</p>
        <ul class="flex flex-col gap-1 text-base">
          <li v-for="[label, to] in c.co" :key="to"><router-link :to="coLink(to)" class="inline-block py-1 hover:text-white">{{ label }}</router-link></li>
        </ul>
      </nav>
      <div>
        <p class="mb-4 text-base font-semibold text-white">{{ c.contacts }}</p>
        <ul class="flex flex-col gap-2 text-base">
          <li><a :href="`tel:${PHONE}`" class="text-lg font-semibold text-white hover:text-amber">{{ WHATSAPP_DISPLAY }}</a></li>
          <li><a href="mailto:burak.kirnapci@inpar.kz" class="hover:text-white">burak.kirnapci@inpar.kz</a></li>
          <li>{{ c.addr }}</li>
          <li>{{ c.hours }}</li>
        </ul>
      </div>
    </div>
    <div class="max-w-[1320px] mx-auto px-5 lg:px-16 py-6 border-t border-white/15 text-base text-[#a8a398]">
      © 2014–{{ year }} INPAR.KZ
    </div>
  </footer>
</template>
