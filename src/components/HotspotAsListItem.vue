<script setup lang="ts">
import type { IProverb } from "../composables/useProverbs.ts";

const props = defineProps<{
  proverb: IProverb;
}>();
</script>

<template>
  <li>
    <img srcset="" :alt="props.proverb.scene" />
    <h2>{{ props.proverb.original || "" }}</h2>
    <div>{{ props.proverb.content }}</div>
  </li>
</template>

<style scoped></style>
