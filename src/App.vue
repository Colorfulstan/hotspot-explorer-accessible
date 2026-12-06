<script setup lang="ts">
import HotspotExplorer from "./components/HotspotExplorer.vue";
</script>

<template>
  <div class="flex flex-col items-center justify-center">
    <header class="p-8">
      <h1 class="text-2xl font-bold">
        Die niederländischen Sprichwörter von Pieter Bruegel (1559)
      </h1>
    </header>
    <main class="w-full">
      <HotspotExplorer />
    </main>
    <footer class="max-w-7xl p-8">
      <p>
        Bild: Pieter Bruegel d. Ä.,
        <cite>Die niederländischen Sprichwörter</cite>, 1559, Gemäldegalerie
        Berlin, gemeinfrei (<a
          href="https://commons.wikimedia.org/wiki/File:Pieter_Brueghel_the_Elder_-_The_Dutch_Proverbs_-_Google_Art_Project.jpg"
          >Wikimedia Commons</a
        >).
      </p>
      <p>
        Sprichwörter und Bedeutungen aus dem
        <a
          href="https://de.wikipedia.org/wiki/Die_niederl%C3%A4ndischen_Sprichw%C3%B6rter"
          >Wikipedia-Artikel <cite>Die niederländischen Sprichwörter</cite></a
        >
        (<a
          href="https://de.wikipedia.org/w/index.php?title=Die_niederl%C3%A4ndischen_Sprichw%C3%B6rter&amp;action=history"
          >Autoren auf Wikipedia</a
        >), lizenziert unter
        <a
          href="https://creativecommons.org/licenses/by-sa/4.0/deed.de"
          hreflang="en"
          >CC BY-SA 4.0</a
        >, Satzzeichen teils angepasst. Bildbeschreibungen: eigene Texte.
      </p>
    </footer>
  </div>
</template>
