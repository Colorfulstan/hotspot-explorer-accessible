<script setup lang="ts">
import { useProverbs } from "../composables/useProverbs.ts";
import HotspotDetail from "./HotspotDetail.vue";
import HotspotContent from "./HotspotContent.vue";

const base = import.meta.env.BASE_URL;
const { proverbs } = useProverbs();
</script>

<template>
  <div class="relative max-w-7xl">
    <img
      :src="`${base}painting/painting-1280.webp`"
      :srcset="
        [640, 960, 1280, 1920, 2560]
          .map((w) => `${base}painting/painting-${w}.webp ${w}w`)
          .join(', ')
      "
      sizes="(min-width: 1280px) 1280px, 100vw"
      width="5649"
      height="4000"
      alt=""
      class="block max-sm:hidden"
    />
    <ul class="sm:absolute sm:inset-0">
      <template v-for="p of proverbs" :key="p.id">
        <HotspotDetail :proverb="p" class="max-sm:hidden" />
        <li class="sm:hidden">
          <HotspotContent :proverb="p" />
        </li>
      </template>
    </ul>
  </div>
</template>

<style scoped></style>
