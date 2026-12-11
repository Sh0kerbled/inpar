<script setup>
import { computed } from "vue";
import { useI18n } from "vue-i18n";
import { MessageCircle, Phone } from "lucide-vue-next";
import { waLink, WHATSAPP_DISPLAY, PHONE } from "../utils/whatsapp";

const { locale } = useI18n();

const copy = {
  ru: {
    title: "Расскажите об объекте — посчитаем и предложим решение",
    lead: "Напишите менеджеру в WhatsApp и пришлите ТЗ, чертежи или фото объекта — инженер изучит их до звонка. Отвечаем в рабочее время, Пн–Пт 09:00–18:00.",
    wa: "Написать в WhatsApp", call: "Позвонить", phone: "WhatsApp и звонки",
    email: "Почта", office: "Офис",
    address: "Алматы, ЖК «Сарыарка», 1-й мкр, 68/4", open2gis: "Открыть в 2GIS",
  },
  kz: {
    title: "Нысан туралы айтыңыз — есептеп, шешім ұсынамыз",
    lead: "Менеджерге WhatsApp-қа жазып, ТТ, сызбаларды немесе нысан суреттерін жіберіңіз — инженер оларды қоңырауға дейін қарап шығады. Жұмыс уақытында жауап береміз, Дс–Жм 09:00–18:00.",
    wa: "WhatsApp-қа жазу", call: "Қоңырау шалу", phone: "WhatsApp және қоңыраулар",
    email: "Пошта", office: "Кеңсе",
    address: "Алматы, «Сарыарка» ТК, 1-ші ш/а, 68/4", open2gis: "2GIS-те ашу",
  },
  en: {
    title: "Tell us about your building and we'll price a solution",
    lead: "Message our manager on WhatsApp and send a brief, drawings or site photos; an engineer will review them before calling. We reply in working hours, Mon–Fri 09:00–18:00.",
    wa: "Message on WhatsApp", call: "Call us", phone: "WhatsApp and calls",
    email: "Email", office: "Office",
    address: "Almaty, Saryarka residential complex, 1st microdistrict, 68/4", open2gis: "Open in 2GIS",
  },
};
const c = computed(() => copy[locale.value] || copy.ru);
</script>

<template>
  <section id="contact" class="bg-white border-t border-line">
    <div class="max-w-[1320px] mx-auto px-5 lg:px-16 py-20 lg:py-28 grid gap-12 lg:grid-cols-2 lg:gap-20">
      <div>
        <h2 class="mb-5 text-[clamp(30px,3.6vw,50px)] leading-[1.08] font-semibold tracking-[-0.025em] text-ink text-balance">{{ c.title }}</h2>
        <p class="mb-9 text-[19px] max-w-[52ch]">{{ c.lead }}</p>
        <div class="flex flex-wrap gap-3">
          <a :href="waLink(locale)" target="_blank" rel="noopener" class="inline-flex items-center gap-3 h-[60px] px-7 rounded-md bg-wa hover:bg-wa-dark text-white text-lg font-semibold transition-colors">
            <MessageCircle class="w-5 h-5" aria-hidden="true" /> {{ c.wa }}
          </a>
          <a :href="`tel:${PHONE}`" class="inline-flex items-center gap-3 h-[60px] px-6 rounded-md border-[1.5px] border-ink text-ink text-lg font-semibold hover:bg-ink hover:text-white transition-colors">
            <Phone class="w-5 h-5" aria-hidden="true" /> {{ c.call }}
          </a>
        </div>
      </div>
      <dl class="self-end border-t border-line">
        <div class="py-4 border-b border-line">
          <dt class="text-base text-muted">{{ c.phone }}</dt>
          <dd><a :href="waLink(locale)" target="_blank" rel="noopener" class="text-xl font-semibold text-ink hover:text-brand">{{ WHATSAPP_DISPLAY }}</a></dd>
        </div>
        <div class="py-4 border-b border-line">
          <dt class="text-base text-muted">{{ c.email }}</dt>
          <dd><a href="mailto:burak.kirnapci@inpar.kz" class="text-xl font-semibold text-ink hover:text-brand">burak.kirnapci@inpar.kz</a></dd>
        </div>
        <div class="py-4 border-b border-line">
          <dt class="text-base text-muted">{{ c.office }}</dt>
          <dd class="text-lg text-ink">
            {{ c.address }} ·
            <a href="https://2gis.kz/almaty/geo/76.852412,43.233071" target="_blank" rel="noopener" class="font-semibold underline underline-offset-4 hover:text-brand">{{ c.open2gis }}</a>
          </dd>
        </div>
      </dl>
    </div>
  </section>
</template>
