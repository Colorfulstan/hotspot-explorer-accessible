<script setup lang="ts">
import { useProverbs } from "../composables/useProverbs.ts";
import HotspotDetail from "./HotspotDetail.vue";
import HotspotAsListItem from "./HotspotAsListItem.vue";

const { proverbs } = useProverbs();
</script>

<template>
  <ul>
    <template v-for="p of proverbs" :key="p.id">
      <HotspotDetail :proverb="p" class="sr-only sm:not-sr-only" />
      <HotspotAsListItem :proverb="p" class="not-sr-only sm:hidden" />
    </template>
  </ul>
</template>

<style scoped></style>
