<script setup>
import { ref, computed, onMounted } from "vue";
import { useI18n } from "vue-i18n";
import { updateSEO } from "../utils/seo";
import {
  Building2,
  Flame,
  Key,
  Cctv,
  Lightbulb,
  Volume2,
  Network,
  Home,
  Car,
  Wifi,
  MonitorPlay,
  Phone,
  Wind,
  Users,
  ShieldAlert,
} from "lucide-vue-next";
import essentaimg from "../assets/objects/1.webp";
import khanshatyr from "../assets/objects/2.webp";
import afd from "../assets/objects/3.webp";
import intercontinental from "../assets/objects/4.webp";
import megaekat from "../assets/objects/5.webp";
import forum from "../assets/objects/6.webp";
import libya from "../assets/objects/7.webp";
import holiday from "../assets/objects/8.webp";
import shymmega from "../assets/objects/9.webp";
import expo from "../assets/objects/10.webp";
import millitary from "../assets/objects/11.webp";
import kairat from "../assets/objects/12.webp";
import mechet from "../assets/objects/13.webp";
import aktobemega from "../assets/objects/14.webp";
import kcell from "../assets/objects/15.webp";
import qyzylordacenter from "../assets/objects/16.webp";
import bnplaza from "../assets/objects/17.webp";
import narxoz from "../assets/objects/18.webp";
import orhun from "../assets/objects/19.webp";
import burabay from "../assets/objects/20.webp";
import astanamotors from "../assets/objects/21.webp";
import Navbar from "@/components/Navbar.vue";
import AppFooter from "@/components/AppFooter.vue";

const { t } = useI18n();

onMounted(() => {
  updateSEO({
    title: "Реализованные проекты — Отели, ТРЦ, бизнес-центры | INPAR.KZ",
    description: "Портфолио завершенных объектов компании INPAR: автоматизация зданий, пожарная безопасность, профессиональный звук и СКУД в Казахстане и СНГ.",
    keywords: "проекты умный дом, автоматизация отелей Алматы, слаботочные системы объекты, портфолио INPAR",
    url: "https://inpar.kz/projects"
  });
});

const activeFilter = ref("all");

const getLocationKey = (location) => {
  const locationMap = {
    Алматы: "almaty",
    Астана: "astana",
    Екатеринбург: "ekaterinburg",
    "Триполи, Ливия": "tripoli",
    Шымкент: "shymkent",
    Туркестан: "turkestan",
    Актобе: "aktobe",
    Қызылорда: "qyzylorda",
    Бурабай: "boroboe",
  };
  return locationMap[location] || location;
};

const getTranslatedLocation = (location) => {
  const key = getLocationKey(location);
  return t(`projects.cities.${key}`);
};

const filters = computed(() => [
  { key: "all", label: t("projects.filters.all") },
  { key: "hotel", label: t("projects.filters.hotel") },
  { key: "mall", label: t("projects.filters.mall") },
  { key: "office", label: t("projects.filters.office") },
  { key: "residential", label: t("projects.filters.residential") },
  { key: "public", label: t("projects.filters.public") },
]);

const systemIcons = computed(() => ({
  fire: { icon: Flame, label: t("projects.systems.fire"), color: "#D00000" },
  access: { icon: Key, label: t("projects.systems.access"), color: "#8A6D2F" },
  cctv: { icon: Cctv, label: t("projects.systems.cctv"), color: "#A8ADB5" },
  lighting: {
    icon: Lightbulb,
    label: t("projects.systems.lighting"),
    color: "#3B82F6",
  },
  audio: {
    icon: Volume2,
    label: t("projects.systems.audio"),
    color: "#8A6D2F",
  },
  network: {
    icon: Network,
    label: t("projects.systems.network"),
    color: "#A8ADB5",
  },
  smart: { icon: Home, label: t("projects.systems.smart"), color: "#3B82F6" },
  parking: {
    icon: Car,
    label: t("projects.systems.parking"),
    color: "#A8ADB5",
  },
  wifi: { icon: Wifi, label: t("projects.systems.wifi"), color: "#3B82F6" },
  tv: { icon: MonitorPlay, label: t("projects.systems.tv"), color: "#8A6D2F" },
  hvac: { icon: Wind, label: t("projects.systems.hvac"), color: "#A8ADB5" },
  conference: {
    icon: Users,
    label: t("projects.systems.conference"),
    color: "#3B82F6",
  },
  phone: { icon: Phone, label: t("projects.systems.phone"), color: "#8A6D2F" },
  security: {
    icon: ShieldAlert,
    label: t("projects.systems.security"),
    color: "#D00000",
  },
}));

const projects = [
  {
    id: 1,
    name: "Almaty Esentai Ritz Carlton Hotel",
    location: "Алматы",
    type: "hotel",
    area: "325 000 м²",
    image: essentaimg,
    systems: ["fire", "access", "cctv", "lighting", "conference"],
  },
  {
    id: 2,
    name: "Astana Khan Shatyr Shopping Mall",
    location: "Астана",
    type: "mall",
    area: "110 000 м²",
    image: khanshatyr,
    systems: ["fire"],
  },
  {
    id: 3,
    name: "Almaty AFD Building",
    location: "Алматы",
    type: "office",
    image: afd,
    systems: ["access"],
  },
  {
    id: 4,
    name: "Almaty InterContinental Hotel",
    location: "Алматы",
    type: "hotel",
    image: intercontinental,
    systems: ["fire", "audio", "conference", "lighting"],
  },
  {
    id: 5,
    name: "Ekaterinburg MEGA Center",
    location: "Екатеринбург",
    type: "mall",
    image: megaekat,
    systems: ["fire", "cctv", "audio", "lighting"],
  },
  {
    id: 6,
    name: "Almaty Forum Shopping Mall",
    location: "Алматы",
    type: "mall",
    image: forum,
    systems: ["fire", "audio", "lighting"],
  },
  {
    id: 7,
    name: "Libya Tripoli El Nasr Hotel",
    location: "Триполи, Ливия",
    type: "hotel",
    image: libya,
    systems: ["fire", "access", "security", "cctv", "lighting"],
  },
  {
    id: 8,
    name: "Almaty Holiday INN Hotel",
    location: "Алматы",
    type: "hotel",
    image: holiday,
    systems: ["cctv", "access", "security", "audio"],
  },
  {
    id: 9,
    name: "Shymkent MEGA Center",
    location: "Шымкент",
    type: "mall",
    image: shymmega,
    systems: ["cctv", "access", "security", "audio", "parking"],
  },
  {
    id: 10,
    name: "Astana EXPO 2017",
    location: "Астана",
    type: "public",
    image: expo,
    systems: ["lighting", "fire"],
  },
  {
    id: 11,
    name: "Astana Military Academy",
    location: "Астана",
    type: "public",
    image: millitary,
    systems: ["lighting", "smart"],
  },
  {
    id: 12,
    name: "Almaty Beshagash KAIRAT Sport Complex",
    location: "Алматы",
    type: "public",
    image: kairat,
    systems: ["audio", "conference", "lighting", "smart", "tv"],
  },
  {
    id: 13,
    name: "Turkistan Hoca Ahmet Yesevi Religious Complex",
    location: "Туркестан",
    type: "public",
    image: mechet,
    systems: ["audio", "fire", "phone", "hvac"],
  },
  {
    id: 14,
    name: "Aktobe City Center Shopping Mall",
    location: "Актобе",
    type: "mall",
    image: aktobemega,
    systems: ["fire", "audio", "cctv", "network", "lighting", "hvac"],
  },
  {
    id: 15,
    name: "Almaty KCELL Administration Building",
    location: "Алматы",
    type: "office",
    image: kcell,
    systems: ["fire", "access", "cctv", "parking", "conference"],
  },
  {
    id: 16,
    name: "Qyzylorda Bastau Business Center",
    location: "Қызылорда",
    type: "office",
    image: qyzylordacenter,
    systems: ["fire", "cctv", "access", "conference", "audio", "hvac"],
  },
  {
    id: 17,
    name: "Almaty BN Plaza",
    location: "Алматы",
    type: "office",
    image: bnplaza,
    systems: ["audio"],
  },
  {
    id: 18,
    name: "Microsoft Almaty Main Office",
    location: "Алматы",
    type: "office",
    image: null,
    systems: ["conference"],
  },
  {
    id: 19,
    name: "NARXOZ University",
    location: "Алматы",
    type: "public",
    image: narxoz,
    systems: ["audio", "conference", "lighting"],
  },
  {
    id: 20,
    name: "Almaty Orhun Medical Center",
    location: "Алматы",
    type: "public",
    image: orhun,
    systems: ["fire", "audio", "access", "network", "cctv"],
  },
  {
    id: 21,
    name: "Boroboe Golf Club VIP Villa",
    location: "Бурабай",
    type: "residential",
    image: burabay,
    systems: ["fire", "cctv", "network", "smart", "hvac"],
  },
  {
    id: 22,
    name: "Almaty Golf Club VIP Villa",
    location: "Алматы",
    type: "residential",
    image: null,
    systems: ["fire", "cctv", "security", "smart", "audio", "wifi", "hvac"],
  },
  {
    id: 23,
    name: "Almaty Arman VIP Home",
    location: "Алматы",
    type: "residential",
    image: null,
    systems: ["fire", "cctv", "smart", "audio", "wifi", "hvac"],
  },
  {
    id: 24,
    name: "Almaty Yubileyni Villa",
    location: "Алматы",
    type: "residential",
    image: null,
    systems: ["smart", "audio"],
  },
  {
    id: 25,
    name: "Shymkent Astana Motors",
    location: "Шымкент",
    type: "office",
    image: astanamotors,
    systems: ["cctv", "access", "security", "audio"],
  },
];

const filteredProjects = computed(() =>
  activeFilter.value === "all"
    ? projects
    : projects.filter((p) => p.type === activeFilter.value),
);
</script>

<template>
  <Navbar />
  <div class="min-h-screen bg-paper">
    <section class="relative py-32 px-6 lg:px-12">
      <div class="max-w-7xl mx-auto">
        <div
          class="mb-16"
        >
          <div class="flex items-center gap-4 mb-4">
            <div class="h-px w-8 bg-[#B45309]" />
            <span
              class="text-[#B45309] text-sm tracking-[0.15em] uppercase font-normal"
            >
              {{ t("projects.badge") }}
            </span>
          </div>
          <div
            class="flex flex-col lg:flex-row lg:items-end lg:justify-between gap-6"
          >
            <h1 class="text-4xl md:text-5xl font-semibold tracking-tight text-[#15171A]">
              {{ t("projects.title") }}
            </h1>
            <div class="flex items-center gap-3">
              <span class="text-4xl font-normal text-[#B45309]"
                >{{ projects.length }}+</span
              >
              <span
                class="text-[#5B5F66] text-sm max-w-[140px] leading-relaxed font-normal"
              >
                {{ t("projects.countLabel") }}
              </span>
            </div>
          </div>
        </div>

        <div class="flex flex-wrap gap-2 mb-12">
          <button
            v-for="filter in filters"
            :key="filter.key"
            @click="activeFilter = filter.key"
            type="button"
            :aria-pressed="activeFilter === filter.key"
            class="relative px-5 min-h-11 text-base border rounded-md transition-all duration-300"
            :class="
              activeFilter === filter.key
                ? 'border-[#B45309] text-[#B45309] bg-[#B45309]/5'
                : 'border-[#D9D5CC] text-[#5B5F66] hover:border-[#B45309]/50 hover:text-[#15171A]'
            "
          >
            {{ filter.label }}
          </button>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <Transition
            v-for="(project, index) in filteredProjects"
            :key="project.id"
            name="project-card"
          >
            <div
              v-reveal="index % 3"
              class="group relative flex flex-col border border-[#D9D5CC] bg-gradient-to-br from-[#FFFFFF]/60 to-[#F4F2ED]/30 overflow-hidden transition-all duration-500 hover:border-[#B45309]/40"
            >
              <div class="relative h-52 overflow-hidden">
                <img
                  v-if="project.image"
                  :src="project.image"
                  :alt="project.name"
                  loading="lazy"
                  width="800"
                  height="450"
                  class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-700"
                />
                <div v-else class="w-full h-full flex items-center justify-center bg-[#F4F2ED] text-[#5B5F66]"><Building2 class="w-12 h-12" :stroke-width="1.2" aria-hidden="true" /></div>
                <div
                  class="absolute inset-0 bg-gradient-to-t from-black/20 to-transparent pointer-events-none"
                />
                <div class="absolute top-4 left-4">
                  <span
                    class="inline-flex items-center px-3 py-1 bg-[#FFFFFF]/80 border border-[#D9D5CC] text-[#5B5F66] text-sm backdrop-blur-sm"
                  >
                    {{ getTranslatedLocation(project.location) }}
                  </span>
                </div>
                <div v-if="project.area" class="absolute top-4 right-4">
                  <span
                    class="inline-flex items-center px-3 py-1 bg-[#B45309]/15 border border-[#B45309]/30 text-[#B45309] text-xs"
                  >
                    {{ project.area }}
                  </span>
                </div>
              </div>

              <div class="flex flex-col flex-1 p-6">
                <h3
                  class="text-xl font-semibold tracking-tight text-[#15171A] mb-4 leading-snug group-hover:text-[#15171A] transition-colors duration-300"
                >
                  {{ project.name }}
                </h3>
                <div class="flex flex-wrap gap-2 mt-auto">
                  <div
                    v-for="sysKey in project.systems"
                    :key="sysKey"
                    class="inline-flex items-center gap-1.5 px-2.5 py-1 border border-[#D9D5CC] bg-[#F4F2ED]/60"
                  >
                    <component
                      :is="systemIcons[sysKey]?.icon"
                      class="w-4 h-4 flex-shrink-0" aria-hidden="true"
                      :style="{ color: systemIcons[sysKey]?.color }"
                      :stroke-width="2"
                    />
                    <span class="text-[#3A3D42] text-sm">
                      {{ systemIcons[sysKey]?.label }}
                    </span>
                  </div>
                </div>
              </div>

              <div
                class="absolute top-0 right-0 w-16 h-16 border-t border-r border-transparent group-hover:border-[#B45309]/30 transition-colors duration-500 pointer-events-none"
              />
            </div>
          </Transition>
        </div>

        <div
          v-if="filteredProjects.length === 0"
          class="flex flex-col items-center justify-center py-24 text-[#5B5F66]"
        >
          <Building2 class="w-12 h-12 mb-4 text-[#D9D5CC]" :stroke-width="1" />
          <p class="text-lg font-normal">{{ t("projects.empty") }}</p>
        </div>
      </div>
    </section>
  </div>
  <AppFooter />
</template>

<style scoped>
.project-card-enter-active {
  transition: all 0.6s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.project-card-leave-active {
  transition: all 0.5s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.project-card-enter-from {
  opacity: 0;
  transform: translateY(50px) scale(0.85);
  
}

.project-card-leave-to {
  opacity: 0;
  transform: translateY(-100px) scale(0.75);
  
}

@keyframes smoothEntry {
  from {
    opacity: 0;
    transform: translateY(50px) scale(0.85);
    
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
    filter: blur(0px);
  }
}
</style>
