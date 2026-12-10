<script setup>
import { ref } from "vue";
import { useIntersectionObserver } from "@vueuse/core";
defineProps({ label: String });
// Callout y-positions for parts 1–4 (main breaker, DIN rows, controller, terminals).
const callouts = [[245, 96], [326, 198], [320, 327], [326, 425]];
const row = Array.from({ length: 12 }, (_, i) => 92 + i * 19);

// Draw the panel once, when it scrolls into view.
const svg = ref(null);
const drawn = ref(window.matchMedia("(prefers-reduced-motion: reduce)").matches);
const { stop } = useIntersectionObserver(svg, ([e]) => e?.isIntersecting && ((drawn.value = true), stop()), { threshold: 0.3 });
const d = (ms) => ({ "--d": `${ms}ms` });
</script>

<template>
  <svg ref="svg" viewBox="0 0 470 560" role="img" :aria-label="label" :class="['w-full h-auto panel-draw', { 'is-in': drawn }]">
    <g fill="none" stroke-width="1.5">
      <rect class="draw" pathLength="1" x="50" y="20" width="310" height="500" rx="4" stroke="#F5A65B" stroke-width="2.5" />
      <rect class="draw" pathLength="1" :style="d(200)" x="70" y="40" width="270" height="460" stroke="#6B6F76" />
      <rect class="draw" pathLength="1" :style="d(300)" x="60" y="520" width="290" height="18" stroke="#6B6F76" />
      <rect class="draw" pathLength="1" :style="d(500)" x="165" y="60" width="80" height="72" rx="3" stroke="#E9E6DF" stroke-width="2" />
      <rect v-for="y in [148, 270, 378]" :key="y" class="fade" :style="d(900)" x="82" :y="y" width="246" height="12" stroke="#6B6F76" stroke-width="1.2" stroke-dasharray="4 3" />
      <line v-for="y in [194, 244, 425]" :key="'l' + y" class="draw" pathLength="1" :style="d(700)" x1="86" :y1="y" x2="324" :y2="y" stroke="#6B6F76" />
      <template v-for="y in [172, 222]" :key="'r' + y">
        <rect v-for="(x, i) in row" :key="x" class="draw" pathLength="1" :style="d(800 + i * 45)" :x="x" :y="y" width="15" height="44" rx="1.5" stroke="#E9E6DF" />
      </template>
      <rect class="draw" pathLength="1" :style="d(1100)" x="92" y="296" width="120" height="62" rx="3" stroke="#E9E6DF" stroke-width="2" />
      <rect v-for="i in 5" :key="'c' + i" class="draw" pathLength="1" :style="d(1200 + i * 45)" :x="207 + i * 19" y="300" width="15" height="54" rx="1.5" stroke="#E9E6DF" />
      <rect v-for="i in 28" :key="'t' + i" class="fade" :style="d(1300 + i * 20)" :x="84 + i * 8" y="404" width="6" height="42" stroke="#E9E6DF" stroke-width="1.2" />
    </g>
    <rect class="fade" :style="d(1200)" x="195" y="80" width="20" height="30" fill="#E9E6DF" />
    <circle v-for="i in 6" :key="'d' + i" class="fade" :style="d(1500 + i * 60)" :cx="86 + i * 18" cy="312" r="3" fill="#F5A65B" />
    <g v-for="([x1, y], i) in callouts" :key="'n' + i" class="fade" :style="d(2000 + i * 250)">
      <line :x1="x1" :y1="y" x2="420" :y2="y" stroke="#F5A65B" stroke-width="1.5" />
      <circle cx="436" :cy="y" r="16" fill="#F5A65B" />
      <text x="436" :y="y + 6" text-anchor="middle" font-size="17" font-weight="700" fill="#15171A">{{ i + 1 }}</text>
    </g>
  </svg>
</template>
