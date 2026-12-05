/**
 * Detail region of the painting that shows one proverb.
 * All values are percentages (0–100) of the full painting, so they stay valid at any image size.
 */
export interface ICrop {
  x: number;
  y: number;
  width: number;
  height: number;
}

/** One proverb of Bruegel's painting, as stored in `src/data/proverbs*.json`. */
export interface IProverb {
  /** URL-safe slug derived from `label`, used for file names such as `public/proverbs/{id}-{width}.webp`. */
  id: string;
  label: string;
  /** The proverb in German */
  title: string;
  /** The Dutch original of the proverb */
  original: string | null;
  /** Explanation of the proverb's meaning as a full sentence. */
  content: string;
  /** Own description of what is depicted; shown as text and used as alt text. */
  scene: string;
  /** position of the dot, in % of the painting width */
  x: number;
  /** position of the dot, in % of the painting height */
  y: number;
  /**
   * Side on which the label is placed relative to the dot.
   * `"left"` when a label on the right would run past the painting's right edge, otherwise `"right"`.
   */
  orientation: "left" | "right";
  crop: ICrop;
}

import data from "../data/proverbs.demo.json";
export function useProverbs() {
  const dataSorted = data as IProverb[];
  // TODO: sorting function

  return {
    proverbs: dataSorted,
  };
}
