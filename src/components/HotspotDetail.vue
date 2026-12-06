<script setup lang="ts">
import type { IProverb } from "../composables/useProverbs.ts";
import { computed } from "vue";
import HotspotContent from "./HotspotContent.vue";

const { proverb } = defineProps<{
  proverb: IProverb;
}>();

const positioningStyle = computed(() => {
  const { x, y } = proverb;
  const xPosition = `left: ${x}%`;
  const yPosition = `top: ${y}%`;

  return `${xPosition}; ${yPosition}`;
});
</script>

<template>
  <li
    class="absolute w-6 -translate-x-1/2 -translate-y-1/2"
    :style="positioningStyle"
  >
    <button
      type="button"
      :aria-label="proverb.title"
      command="show-modal"
      :commandfor="proverb.id"
      class="size-6 cursor-pointer rounded-full bg-red-700/30 ring-4 ring-black outline-2 outline-white hover:bg-red-700 focus:bg-red-700 focus:ring-white focus:outline-black"
    />
    <dialog
      :id="proverb.id"
      class="m-auto backdrop:backdrop-blur-sm"
      :aria-label="proverb.title"
    >
      <div class="relative flex">
        <button
          class="absolute top-0 right-0 z-10 size-10 cursor-pointer bg-white/60 outline-white hover:outline-3"
          type="button"
          command="close"
          :commandfor="proverb.id"
        >
          <span aria-hidden="true" class="text-3xl font-bold text-black"
            >X</span
          >
          <span class="sr-only">Schließen</span>
        </button>
        <HotspotContent :proverb is-embedded />
      </div>
    </dialog>
  </li>
</template>

<style scoped></style>
