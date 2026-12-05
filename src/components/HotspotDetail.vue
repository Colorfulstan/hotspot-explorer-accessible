<script setup lang="ts">
import type { IProverb } from "../composables/useProverbs.ts";

const props = defineProps<{
  proverb: IProverb;
}>();
</script>

<template>
  <li>
    <!--  TODO: dot styling -->
    <!--  TODO: focus styling -->
    <button
      :aria-label="props.proverb.title"
      command="show-modal"
      :commandfor="props.proverb.id"
    ></button>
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
