/// <reference types="vitest/config" />
import vue from "@vitejs/plugin-vue";
import { defineConfig } from "vite";
import tailwindcss from "@tailwindcss/vite";

// https://vite.dev/config/
export default defineConfig({
  // GitHub Pages serves the demo under /<repo-name>/
  base: "/hotspot-explorer-accessible/",
  plugins: [tailwindcss(), vue()],
  test: {
    environment: "jsdom",
  },
});
