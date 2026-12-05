<script setup lang="ts">
import { useProverbs } from "../composables/useProverbs.ts";
import HotspotDetail from "./HotspotDetail.vue";
import HotspotAsListItem from "./HotspotAsListItem.vue";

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
        <HotspotDetail
          :proverb="p"
          class="sr-only sm:not-sr-only sm:absolute sm:w-6"
        />
        <HotspotAsListItem :proverb="p" class="not-sr-only sm:hidden" />
      </template>
    </ul>
  </div>
</template>

<style scoped></style>
