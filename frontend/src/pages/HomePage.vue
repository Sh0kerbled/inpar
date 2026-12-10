<script setup>
import { computed, watch } from "vue";
import { useI18n } from "vue-i18n";
import { ArrowRight, MessageCircle, Check } from "lucide-vue-next";
import PanelDrawing from "../components/PanelDrawing.vue";
import Navbar from "../components/Navbar.vue";
import ContactSection from "../components/ContactSection.vue";
import AppFooter from "../components/AppFooter.vue";
import { updateSEO } from "../utils/seo";
import { waLink, PHONE, WHATSAPP_DISPLAY } from "../utils/whatsapp";
import { home, brands, worksInNames } from "../content/home.js";
import heroImg from "../assets/objects/1.webp";
import khanImg from "../assets/objects/2.webp";
import expoImg from "../assets/objects/10.webp";
import yasawiImg from "../assets/objects/13.webp";
import intercontImg from "../assets/objects/4.webp";
import kcellImg from "../assets/objects/15.webp";
import aktobeImg from "../assets/objects/14.webp";
import villaImg from "../assets/objects/20.webp";

const { locale } = useI18n();
const c = computed(() => home[locale.value] || home.ru);
const prefix = computed(() => (locale.value === "ru" ? "" : `/${locale.value}`));
const serviceLink = (slug) => (slug.startsWith("#") ? slug : `${prefix.value}/services/${slug}`);

const objectImages = [khanImg, expoImg, yasawiImg, intercontImg, kcellImg, aktobeImg];

watch(
  locale,
  (l) => updateSEO({ title: c.value.seoTitle, description: c.value.lead, url: `https://inpar.kz${l === "ru" ? "/" : `/${l}`}`, lang: l }),
  { immediate: true },
);
</script>

<template>
  <div class="min-h-screen bg-paper text-body overflow-x-clip">
    <a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:left-2 focus:z-[60] focus:bg-white focus:text-ink focus:px-4 focus:py-2 focus:rounded">
      {{ { ru: "К содержанию", kz: "Мазмұнға өту", en: "Skip to content" }[locale] }}
    </a>
    <Navbar />

    <!-- HERO: the offer is the H1, the real object is the picture -->
    <header class="relative pt-[72px] min-h-[min(860px,100svh)] flex flex-col text-white bg-[#0e1420] overflow-hidden">
      <img :src="heroImg" alt="" fetchpriority="high" class="hero-settle absolute inset-0 w-full h-full object-cover object-[70%_40%]" />
      <div aria-hidden="true" class="absolute inset-0 bg-[linear-gradient(90deg,rgba(8,12,20,.92)_0%,rgba(8,12,20,.75)_45%,rgba(8,12,20,.2)_80%)] max-md:bg-[rgba(8,12,20,.78)]"></div>
      <div class="relative flex-1 flex flex-col justify-center max-w-[1320px] w-full mx-auto px-5 lg:px-16 py-14">
        <p class="hero-rise mb-5 text-lg font-medium text-[#f5c79a]">{{ c.eyebrow }}</p>
        <h1 class="hero-rise [--i:1] mb-6 text-[clamp(34px,5vw,68px)] leading-[1.06] font-semibold tracking-[-0.03em] max-w-[18ch] text-balance">{{ c.h1 }}</h1>
        <p class="hero-rise [--i:2] mb-9 text-lg md:text-[20px] leading-relaxed max-w-[54ch]">{{ c.lead }}</p>
        <div class="hero-rise [--i:3] flex flex-wrap items-center gap-x-8 gap-y-4">
          <a :href="waLink(locale)" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-3 h-[60px] px-7 rounded-md bg-amber text-ink text-lg font-semibold hover:bg-[#f7b87a] transition-colors max-sm:w-full">
            <MessageCircle class="w-5 h-5" aria-hidden="true" /> {{ c.ctaWa }}
          </a>
          <a :href="`tel:${PHONE}`" class="text-lg text-white/80 hover:text-white transition-colors">
            {{ c.ctaCall }} <span class="font-semibold text-white whitespace-nowrap underline underline-offset-4 decoration-white/40">{{ WHATSAPP_DISPLAY }}</span>
          </a>
        </div>
      </div>
      <div class="relative max-w-[1320px] w-full mx-auto px-5 lg:px-16 pb-12">
        <div class="hero-rise [--i:5] flex flex-wrap items-baseline gap-x-7 gap-y-2 pt-5 border-t border-white/30 text-lg">
          <span class="text-white/80">{{ c.worksIn }}</span>
          <span v-for="n in worksInNames(locale)" :key="n" class="font-semibold">{{ n }}</span>
        </div>
      </div>
      <p class="absolute right-5 lg:right-8 bottom-3 text-sm text-white/60">{{ c.photoNote }}</p>
    </header>

    <main id="main" tabindex="-1">
      <!-- NUMBERS, each with what it means -->
      <section :aria-label="c.statsLabel" class="bg-white border-b border-line">
        <dl class="max-w-[1320px] mx-auto px-5 lg:px-16 py-14 grid gap-x-8 gap-y-10 sm:grid-cols-2 xl:grid-cols-4">
          <div v-for="([num, text], i) in c.stats" :key="num" v-reveal="i" class="flex flex-col-reverse justify-end border-l-2 border-line pl-5">
            <dt class="mt-2.5 text-lg leading-normal">{{ text }}</dt>
            <dd class="text-[32px] leading-[1.1] text-balance font-semibold tracking-[-0.03em] text-ink">{{ num }}</dd>
          </div>
        </dl>
      </section>

      <!-- THREE DIRECTIONS: outcome first, then what's inside -->
      <section id="services" class="max-w-[1320px] mx-auto px-5 lg:px-16 py-20 lg:py-28">
        <div v-reveal class="flex flex-wrap gap-x-16 gap-y-6 items-end mb-14">
          <h2 class="flex-[1_1_520px] text-[clamp(32px,3.8vw,54px)] leading-[1.08] font-semibold tracking-[-0.025em] text-ink text-balance">{{ c.dirTitle }}</h2>
          <p class="flex-[1_1_380px] text-[20px] max-w-[48ch]">{{ c.dirLead }}</p>
        </div>
        <div class="grid gap-6 lg:grid-cols-3">
          <article v-for="(d, i) in c.directions" :key="d.title" v-reveal="i" class="flex flex-col bg-white border border-line rounded-lg overflow-hidden">
            <div class="px-8 pt-8 pb-7 border-b border-line">
              <span class="text-lg font-semibold text-brand tabular-nums">0{{ i + 1 }}</span>
              <h3 class="mt-2 mb-3 text-[28px] leading-tight font-semibold tracking-[-0.015em] text-ink">{{ d.title }}</h3>
              <p class="text-[20px] leading-snug">{{ d.outcome }}</p>
            </div>
            <ul class="px-8 py-3 flex-1 text-[20px] text-ink">
              <li v-for="[label, slug] in d.items" :key="label" class="border-b border-[#e6e2d9] last:border-0">
                <router-link :to="serviceLink(slug)" class="block py-4 hover:text-brand">{{ label }}</router-link>
              </li>
            </ul>
            <component
              :is="d.more[1].startsWith('#') ? 'a' : 'router-link'"
              v-bind="d.more[1].startsWith('#') ? { href: d.more[1] } : { to: serviceLink(d.more[1]) }"
              class="flex justify-between px-8 py-5 border-t border-line text-lg font-semibold text-ink hover:bg-paper"
            >
              {{ d.more[0] }} <ArrowRight class="w-5 h-5 text-brand" aria-hidden="true" />
            </component>
          </article>
        </div>
      </section>

      <!-- CASE STUDY -->
      <section id="objects" class="bg-white border-t border-line grid lg:grid-cols-2">
        <img :src="heroImg" :alt="c.caseTitle" loading="lazy" class="w-full h-72 lg:h-full lg:min-h-[640px] object-cover object-[50%_30%]" />
        <div v-reveal class="px-5 lg:px-20 py-16 lg:py-24">
          <p class="mb-3 text-lg font-semibold text-brand">{{ c.caseEyebrow }}</p>
          <h2 class="mb-3 text-[clamp(30px,3.4vw,46px)] leading-[1.1] font-semibold tracking-[-0.025em] text-ink">{{ c.caseTitle }}</h2>
          <p class="mb-9 text-[20px] text-muted">{{ c.caseMeta }}</p>
          <h3 class="mb-3 text-[20px] font-semibold text-ink">{{ c.caseInstalled }}</h3>
          <ul class="border-t border-line">
            <li v-for="s in c.caseSystems" :key="s" class="py-3.5 border-b border-line text-[20px] text-ink">{{ s }}</li>
          </ul>
        </div>
      </section>

      <!-- OBJECTS: two large, four compact -->
      <section class="border-t border-line">
        <div class="max-w-[1320px] mx-auto px-5 lg:px-16 py-20 lg:py-28">
          <div v-reveal class="flex flex-wrap justify-between items-end gap-5 mb-12">
            <h2 class="text-[clamp(30px,3.8vw,54px)] leading-[1.08] font-semibold tracking-[-0.025em] text-ink max-w-[20ch]">{{ c.objTitle }}</h2>
            <router-link :to="`${prefix}/projects`" class="inline-flex items-center gap-2.5 h-[54px] px-6 rounded-md border-[1.5px] border-ink text-ink text-lg font-semibold hover:bg-ink hover:text-white transition-colors">
              {{ c.objAll }} <ArrowRight class="w-5 h-5" aria-hidden="true" />
            </router-link>
          </div>
          <ul class="grid gap-6 md:grid-cols-2 mb-6">
            <li v-for="([name, type, systems], i) in c.objects.slice(0, 2)" :key="name" v-reveal="i" class="group relative h-[380px] lg:h-[460px] rounded-md overflow-hidden text-white">
              <img :src="objectImages[i]" :alt="name" loading="lazy" class="absolute inset-0 w-full h-full object-cover transition-transform duration-700 ease-out group-hover:scale-[1.04]" />
              <div class="absolute inset-x-0 bottom-0 px-8 pt-20 pb-7 bg-[linear-gradient(180deg,rgba(10,12,16,0)_0%,rgba(10,12,16,.85)_55%)]">
                <h3 class="mb-1 text-[28px] font-semibold">{{ name }}</h3>
                <p class="text-lg">{{ type }} · {{ systems }}</p>
              </div>
            </li>
          </ul>
          <ul class="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
            <li v-for="([name, , systems], i) in c.objects.slice(2)" :key="name" v-reveal="i" class="group flex flex-col bg-white rounded-md overflow-hidden">
              <div class="overflow-hidden"><img :src="objectImages[i + 2]" :alt="name" loading="lazy" class="w-full h-[190px] object-cover transition-transform duration-700 ease-out group-hover:scale-[1.05]" /></div>
              <div class="px-5 pt-5 pb-6">
                <h3 class="mb-1.5 text-[20px] font-semibold text-ink">{{ name }}</h3>
                <p class="text-lg">{{ systems }}</p>
              </div>
            </li>
          </ul>
        </div>
      </section>

      <!-- PRODUCTION: a drawing of what's inside a panel until workshop photos arrive -->
      <section id="production" class="bg-ink text-[#e9e6df]">
        <div class="max-w-[1320px] mx-auto px-5 lg:px-16 py-20 lg:py-28">
          <div v-reveal class="flex flex-wrap gap-x-20 gap-y-8 items-end mb-14">
            <div class="flex-[1_1_520px]">
              <p class="mb-4 text-lg font-semibold text-amber">{{ c.prodEyebrow }}</p>
              <h2 class="text-[clamp(30px,3.8vw,54px)] leading-[1.08] font-semibold tracking-[-0.025em] text-white text-balance">{{ c.prodTitle }}</h2>
            </div>
            <p class="flex-[1_1_380px] text-[20px] text-[#cfcac0]">{{ c.prodLead }}</p>
          </div>
          <div class="grid gap-12 lg:gap-20 lg:grid-cols-[5fr_6fr] items-center">
            <figure class="max-w-[470px] w-full mx-auto">
              <PanelDrawing :label="c.prodDrawing" />
              <figcaption class="mt-4 text-center text-lg text-[#a9a49a]">{{ c.prodCaption }}</figcaption>
            </figure>
            <div>
              <ol class="mb-8 border-t border-[#3a3d42]">
                <li v-for="([title, text], i) in c.prodParts" :key="title" v-reveal="i + 1" class="flex gap-5 py-5 border-b border-[#3a3d42]">
                  <span class="shrink-0 w-9 h-9 rounded-full bg-amber text-ink font-semibold flex items-center justify-center" aria-hidden="true">{{ i + 1 }}</span>
                  <div>
                    <p class="text-[20px] font-semibold text-white">{{ title }}</p>
                    <p class="text-lg text-[#cfcac0]">{{ text }}</p>
                  </div>
                </li>
              </ol>
              <ul class="mb-9 flex flex-wrap gap-2">
                <li v-for="t in c.prodTypes" :key="t" class="px-4 py-2 rounded-full border border-[#5b5f66] text-lg font-medium text-white">{{ t }}</li>
              </ul>
              <a :href="waLink(locale)" target="_blank" rel="noopener" class="inline-flex items-center gap-3 h-14 px-6 rounded-md bg-amber text-ink text-lg font-semibold hover:bg-[#f7b87a] transition-colors">
                {{ c.prodCta }} <ArrowRight class="w-5 h-5" aria-hidden="true" />
              </a>
            </div>
          </div>
        </div>
      </section>

      <!-- SMART HOME: a sample control screen and one scene spelled out -->
      <section class="bg-white">
        <div class="max-w-[1320px] mx-auto px-5 lg:px-16 py-20 lg:py-28 grid gap-14 lg:grid-cols-[360px_1fr] lg:gap-24 items-center">
          <figure v-reveal role="img" :aria-label="c.phone.label" class="mx-auto w-full max-w-[340px]">
            <div aria-hidden="true" class="p-3.5 rounded-[44px] bg-ink shadow-[0_30px_60px_rgba(21,23,26,.18)]">
              <div class="rounded-[32px] bg-[#1f2227] px-5 pt-7 pb-6 text-white flex flex-col gap-4">
                <div>
                  <p class="text-[15px] text-[#a9a49a]">{{ c.phone.title }}</p>
                  <p class="text-[26px] font-semibold">{{ c.phone.temp }}</p>
                </div>
                <div class="grid grid-cols-2 gap-2.5">
                  <div v-for="(s, i) in c.phone.scenes" :key="s" :class="['p-3.5 rounded-[14px] text-base font-semibold', i === 3 ? 'bg-amber text-ink' : 'bg-[#2c3036]']">{{ s }}</div>
                </div>
                <div class="flex flex-col gap-0.5 rounded-[14px] overflow-hidden">
                  <div v-for="[room, t] in c.phone.rooms" :key="room" class="flex justify-between px-3.5 py-3 bg-[#2c3036] text-[15px]"><span>{{ room }}</span><span class="font-semibold">{{ t }}</span></div>
                </div>
                <div class="relative h-[120px] rounded-[14px] overflow-hidden">
                  <img :src="villaImg" alt="" loading="lazy" class="w-full h-full object-cover" />
                  <span class="absolute left-2.5 bottom-2 px-2 py-0.5 rounded-md bg-black/60 text-[13px]">{{ c.phone.camera }}</span>
                </div>
              </div>
            </div>
            <figcaption class="mt-4 text-center text-lg text-muted">{{ c.phone.caption }}</figcaption>
          </figure>
          <div v-reveal="1">
            <p class="mb-4 text-lg font-semibold text-brand">{{ c.homeEyebrow }}</p>
            <h2 class="mb-5 text-[clamp(30px,3.4vw,48px)] leading-[1.1] font-semibold tracking-[-0.025em] text-ink text-balance">{{ c.homeTitle }}</h2>
            <p class="mb-9 text-[20px] max-w-[46ch]">{{ c.homeLead }}</p>
            <div class="mb-8 p-6 sm:p-8 bg-paper rounded-lg">
              <p class="mb-4 text-[20px] font-semibold text-ink">{{ c.scenarioTitle }}</p>
              <ul class="flex flex-col gap-3 text-[20px] text-ink">
                <li v-for="s in c.scenario" :key="s" class="flex gap-3.5 items-center"><Check class="w-[22px] h-[22px] shrink-0 text-brand" :stroke-width="2.5" aria-hidden="true" />{{ s }}</li>
              </ul>
            </div>
            <p class="mb-8 text-lg">{{ c.homeAlso }}</p>
            <a :href="waLink(locale)" target="_blank" rel="noopener" class="inline-flex items-center gap-3 h-14 px-6 rounded-md bg-amber hover:bg-[#f7b87a] text-ink text-lg font-semibold transition-colors">
              <MessageCircle class="w-5 h-5" aria-hidden="true" /> {{ c.homeCta }}
            </a>
            <p class="mt-5 text-lg text-muted">{{ c.homeNote }}</p>
          </div>
        </div>
      </section>

      <!-- PROCESS -->
      <section id="process" class="bg-white border-y border-line">
        <div class="max-w-[1320px] mx-auto px-5 lg:px-16 py-20 lg:py-28">
          <div v-reveal class="flex flex-wrap gap-x-16 gap-y-5 items-end mb-12">
            <h2 class="flex-[1_1_420px] text-[clamp(30px,3.8vw,54px)] leading-[1.08] font-semibold tracking-[-0.025em] text-ink">{{ c.procTitle }}</h2>
            <p class="flex-[1_1_380px] text-lg">{{ c.procLead }}</p>
          </div>
          <ol class="border-t border-line">
            <li v-for="([title, text, gets], i) in c.steps" :key="title" v-reveal="i" class="grid gap-x-8 gap-y-2 py-7 border-b border-line md:grid-cols-[64px_1fr_1fr]">
              <span class="text-[32px] leading-none font-semibold text-brand" aria-hidden="true">{{ i + 1 }}</span>
              <div>
                <h3 class="mb-1 text-[24px] font-semibold text-ink">{{ title }}</h3>
                <p class="text-lg">{{ text }}</p>
              </div>
              <p class="text-lg text-ink md:pt-1"><b class="font-semibold">{{ c.youGet }}</b> {{ gets }}</p>
            </li>
          </ol>
        </div>
      </section>

      <!-- BRANDS (text until real logo files are supplied) -->
      <section aria-labelledby="brands-title" class="max-w-[1320px] mx-auto px-5 lg:px-16 py-20 lg:py-24">
        <div class="flex flex-wrap gap-x-16 gap-y-4 items-end mb-10">
          <h2 id="brands-title" class="flex-[1_1_520px] text-[clamp(28px,3vw,42px)] leading-[1.1] font-semibold tracking-[-0.02em] text-ink">{{ c.brandsTitle }}</h2>
          <p class="flex-[1_1_380px] text-lg">{{ c.brandsLead }}</p>
        </div>
        <ul v-reveal class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 border-t border-l border-line">
          <li v-for="b in brands" :key="b" class="h-24 flex items-center justify-center border-r border-b border-line bg-white text-xl font-semibold text-ink tracking-tight">{{ b }}</li>
        </ul>
      </section>

      <ContactSection />
    </main>
    <AppFooter />
  </div>
</template>
