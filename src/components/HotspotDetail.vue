<script setup lang="ts">
import type { IProverb } from "../composables/useProverbs.ts";
import { computed } from "vue";

const props = defineProps<{
  proverb: IProverb;
}>();

const positioningStyle = computed(() => {
  const { x, y } = props.proverb;
  const xPosition = `left: ${x}%`;
  const yPosition = `top: ${y}%`;

  return `${xPosition}; ${yPosition}`;
});
</script>

<template>
  <li class="-translate-x-1/2 -translate-y-1/2" :style="positioningStyle">
    <button
      type="button"
      :aria-label="props.proverb.title"
      command="show-modal"
      :commandfor="props.proverb.id"
      class="size-6 cursor-pointer rounded-full bg-red-700/30 ring-4 ring-black outline-2 outline-white hover:bg-red-700 focus-visible:bg-red-700 focus-visible:ring-white focus-visible:outline-black"
    />
    <dialog :id="props.proverb.id">
      <img srcset="" :alt="props.proverb.scene" />
      <h2>{{ props.proverb.original || "" }}</h2>
      <div>{{ props.proverb.content }}</div>
      <button aria-label="Close">
        <span class="not-sr-only">X</span>
      </button>
    </dialog>
  </li>
</template>

<style scoped></style>
