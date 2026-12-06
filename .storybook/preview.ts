import { definePreview } from "@storybook/vue3-vite";
import addonA11y from "@storybook/addon-a11y";
import addonDocs from "@storybook/addon-docs";
import { viewports } from "./viewports";
import "../src/style.css";

// Storybook's preview page says lang="en"; match index.html so screen readers and axe treat stories as German
document.documentElement.lang = "de";

export default definePreview({
  addons: [addonA11y(), addonDocs()],
  parameters: {
    viewport: { options: viewports },
    a11y: {
      options: {
        // Tags select the rules to run; this also enables target-size (WCAG 2.5.8, 24×24 px), which axe-core leaves off by default
        runOnly: [
          "wcag2a",
          "wcag2aa",
          "wcag21a",
          "wcag21aa",
          "wcag22aa",
          "best-practice",
        ],
      },
      // Violations fail story tests once @storybook/addon-vitest is set up; the panel shows them either way
      test: "error",
    },
    controls: {
      matchers: {
        color: /(background|color)$/i,
        date: /Date$/i,
      },
    },
  },
});
