import preview from "../../.storybook/preview";
import type { ViewportKey } from "../../.storybook/viewports";
import HotspotExplorer from "./HotspotExplorer.vue";

const meta = preview.meta({
  title: "HotspotExplorer",
  component: HotspotExplorer,
  parameters: { layout: "fullscreen" },
});

export default meta;

/** Fixes the viewport for a story; the toolbar can't change it there. */
const at = (value: ViewportKey) => ({
  globals: { viewport: { value, isRotated: false } },
});

export const Default = meta.story({});

export const ListOnSmallScreens = meta.story({
  name: "small screens show it as list item",
  ...at("belowSm"),
});

export const Phone = meta.story({ name: "Works on phones", ...at("phone") });

/**
 * 400% browser zoom on a 1280×1024 screen leaves a 320×256 CSS px viewport (WCAG 1.4.10 Reflow).
 * Elements keep their size in CSS px, so layout, wrapping and media queries match real zoom; only the preview looks smaller.
 * Set the toolbar zoom to 400% to see it at real size; that only magnifies the view.
 *
 * Not covered: real zoom raises `devicePixelRatio` to 4, so `srcset` picks larger images.
 * Check that in Chrome DevTools device mode with DPR 4.
 */
export const Zoom400 = meta.story({ name: "Works scaled", ...at("zoom400") });

export const BelowMd = meta.story({
  name: "Below md (767px)",
  ...at("belowMd"),
});

export const BelowLg = meta.story({
  name: "Below lg (1023px)",
  ...at("belowLg"),
});

export const BelowXl = meta.story({
  name: "Below xl (1279px)",
  ...at("belowXl"),
});
