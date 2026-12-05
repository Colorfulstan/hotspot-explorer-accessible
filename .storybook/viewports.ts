import type { Viewport } from "storybook/viewport";

/**
 * Viewports for checking the layout. Each breakpoint is tested 1px below the Tailwind breakpoint, where the smaller layout must still work.
 * Keys are used in stories as `globals: { viewport: { value: "<key>" } }`.
 */
export const viewports = {
  phone: {
    name: "Phone 320",
    styles: { width: "320px", height: "568px" },
    type: "mobile",
  },
  // 400% zoom on a 1280×1024 screen leaves 320×256 CSS px (WCAG 1.4.10 Reflow)
  zoom400: {
    name: "400% zoom (1280×1024)",
    styles: { width: "320px", height: "256px" },
    type: "mobile",
  },
  belowSm: {
    name: "639 (below sm)",
    styles: { width: "639px", height: "900px" },
    type: "mobile",
  },
  belowMd: {
    name: "767 (below md)",
    styles: { width: "767px", height: "1024px" },
    type: "tablet",
  },
  belowLg: {
    name: "1023 (below lg)",
    styles: { width: "1023px", height: "768px" },
    type: "tablet",
  },
  belowXl: {
    name: "1279 (below xl)",
    styles: { width: "1279px", height: "800px" },
    type: "desktop",
  },
} satisfies Record<string, Viewport>;

export type ViewportKey = keyof typeof viewports;
