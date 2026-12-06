<script setup lang="ts">
import type { IProverb } from "../composables/useProverbs.ts";

const { proverb } = defineProps<{
  proverb: IProverb;
  isEmbedded?: boolean;
}>();

const base = import.meta.env.BASE_URL;
</script>

<template>
  <component
    :is="isEmbedded ? 'div' : 'details'"
    class="group relative overflow-hidden border-b border-gray-300"
  >
    <summary v-if="!isEmbedded" class="cursor-pointer p-4">
      {{ proverb.title }}
    </summary>

    <img
      :src="`${base}proverbs/${proverb.id}-480.webp`"
      :srcset="
        [320, 480, 640]
          .map((w) => `${base}proverbs/${proverb.id}-${w}.webp ${w}w`)
          .join(', ')
      "
      :alt="proverb.scene"
      width="640"
      height="480"
      class="mb-4"
    />
    <div class="top-0 left-0 w-full bg-white/80 px-8 pb-4 text-lg">
      <h2 v-if="isEmbedded" class="mb-2 border-b border-gray-300 pb-2">
        {{ proverb.title }}
      </h2>
      <p v-if="proverb.original" lang="nl">{{ proverb.original }}</p>
    </div>
    <div class="bottom-0 left-0 m-0 w-full bg-white/90 px-8 pb-12">
      {{ proverb.content }}
    </div>
  </component>
</template>

<style scoped></style>
