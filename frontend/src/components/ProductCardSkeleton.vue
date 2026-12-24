<template>
  <!-- Same box sizes as ProductCard, so nothing jumps when products arrive. -->
  <div aria-hidden="true" class="flex h-full flex-col overflow-hidden rounded-lg border border-line bg-white">
    <div class="aspect-square w-full border-b border-line p-3 sm:p-4">
      <div class="h-full w-full rounded-md bg-soft motion-safe:animate-pulse"></div>
    </div>
    <div class="flex flex-1 flex-col p-3 sm:p-4 motion-safe:animate-pulse">
      <div class="mb-2 h-12 py-1">
        <div class="mb-2 h-4 rounded bg-soft"></div>
        <div class="h-4 w-2/3 rounded bg-soft"></div>
      </div>
      <div class="mt-auto">
        <div class="h-8 py-1"><div class="h-6 w-1/2 rounded bg-soft"></div></div>
        <div class="mt-1 h-5 py-1"><div class="h-3 w-1/3 rounded bg-soft"></div></div>
      </div>
    </div>
  </div>
</template>
