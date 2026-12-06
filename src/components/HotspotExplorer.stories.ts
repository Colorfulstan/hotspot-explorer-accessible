import { expect, within } from "storybook/test";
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

const title = "Wer Feuer frisst, scheißt Funken";

Default.test(
  "opens a named dialog with focus on its close button",
  async ({ canvas, userEvent }) => {
    await userEvent.click(canvas.getByRole("button", { name: title }));

    const dialog = await canvas.findByRole("dialog", { name: title });
    await expect(
      within(dialog).getByRole("button", { name: "Schließen" }),
    ).toHaveFocus();
  },
);

// userEvent.click reaches an element even when something covers it, so check what a real pointer would hit
Default.test(
  "keeps the close button on top of the dialog content",
  async ({ canvas, userEvent }) => {
    await userEvent.click(canvas.getByRole("button", { name: title }));
    const dialog = await canvas.findByRole("dialog", { name: title });
    const close = within(dialog).getByRole("button", { name: "Schließen" });

    const { x, y, width, height } = close.getBoundingClientRect();
    const hit = document.elementFromPoint(x + width / 2, y + height / 2);

    await expect(close.contains(hit)).toBe(true);
  },
);

Default.test(
  "returns focus to the hotspot after closing with the button",
  async ({ canvas, userEvent }) => {
    const hotspot = canvas.getByRole("button", { name: title });
    await userEvent.click(hotspot);
    const dialog = await canvas.findByRole("dialog", { name: title });

    await userEvent.click(
      within(dialog).getByRole("button", { name: "Schließen" }),
    );

    await expect(dialog).not.toBeVisible();
    await expect(hotspot).toHaveFocus();
  },
);

Default.test(
  "marks the Dutch original as Dutch",
  async ({ canvas, userEvent }) => {
    await userEvent.click(canvas.getByRole("button", { name: title }));
    const dialog = await canvas.findByRole("dialog", { name: title });

    await expect(
      within(dialog).getByText("Wie vuur eet, schijt vonken"),
    ).toHaveAttribute("lang", "nl");
  },
);

export const ListOnSmallScreens = meta.story({
  name: "small screens show it as list item",
  ...at("belowSm"),
});

ListOnSmallScreens.test(
  "hides the hotspots from everyone, not just visually",
  async ({ canvas }) => {
    await expect(canvas.queryByRole("button", { name: title })).toBeNull();
    await expect(canvas.getAllByRole("listitem")).toHaveLength(7);
  },
);

ListOnSmallScreens.test(
  "puts the first tab stop on a visible entry",
  async ({ canvas, userEvent }) => {
    await userEvent.tab();

    const summary = canvas.getByText(title, { selector: "summary" });
    await expect(summary).toHaveFocus();
    await expect(summary).toBeVisible();
  },
);

// Simulated Enter/Escape don't trigger native browser behaviour (toggling <details>, closing <dialog>), so these tests click
ListOnSmallScreens.test(
  "shows the meaning once an entry is opened",
  async ({ canvas, userEvent }) => {
    const summary = canvas.getByText(title, { selector: "summary" });

    await userEvent.click(summary);

    const entry = within(summary.closest("details")!);
    await expect(
      entry.getByText("Wer Gefährliches unternimmt", { exact: false }),
    ).toBeVisible();
  },
);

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
