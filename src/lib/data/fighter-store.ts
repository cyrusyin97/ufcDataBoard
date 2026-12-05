import type { Context, Stage } from "@/lib/performance/contracts";
import {
  bundleSchema,
  idSchema,
  mediaSchema,
  type FighterBundle,
} from "@/lib/domain/contracts";
import type { RankingsData } from "@/components/rankings/types";
import { fighterSummary } from "./summary";
export class UnknownFighterError extends Error {
  constructor() {
    super("The fighter is not in this dataset.");
  }
}
export class FighterStore {
  private bundles = new Map<string, FighterBundle>();
  private media: ReturnType<typeof mediaSchema.parse> | null = null;
  constructor(
    private data: RankingsData,
    private initial: FighterBundle | null,
    private request: typeof fetch = (input, init) => fetch(input, init),
    initialFull = false,
  ) {
    if (initial && initialFull) this.bundles.set(initial.profile.id, initial);
  }
  private async json(
    file: string,
    signal: AbortSignal,
    trace?: Context,
    priority?: RequestPriority,
  ) {
    const stage: Stage = file.startsWith("fighters/")
      ? "fighter"
      : file.startsWith("bouts/")
        ? "bout"
        : file.startsWith("bout-references/")
          ? "reference"
          : file === "index.json"
            ? "index"
            : "media";
    const end = trace?.span(stage, "miss");
    try {
      const init: RequestInit = priority ? { signal, priority } : { signal };
      const response = await this.request(
        `/data/v1/${this.data.datasetVersion}/${file}`,
        init,
      );
      // A missing versioned bundle identifies a fighter outside this dataset.
      if (response.status === 404 && stage === "fighter")
        throw new UnknownFighterError();
      if (!response.ok) throw new Error("Fighter request failed.");
      const json = await response.json();
      end?.();
      return json;
    } catch (error) {
      end?.(signal.aborted ? "cancelled" : "error");
      throw error;
    }
  }
  async load(
    id: string,
    signal: AbortSignal,
    full = true,
    trace?: Context,
    priority?: RequestPriority,
  ): Promise<FighterBundle> {
    if (!idSchema.safeParse(id).success) throw new UnknownFighterError();
    const cached = this.bundles.get(id);
    if (cached) {
      trace?.span("fighter", "hit")?.();
      this.bundles.delete(id);
      this.bundles.set(id, cached);
      return cached;
    }
    if (!full && this.initial?.profile.id === id) {
      trace?.span("fighter", "hit")?.();
      return this.initial;
    }
    const bundle = bundleSchema.parse(
      await this.json(`fighters/${id}.json`, signal, trace, priority),
    );
    if (
      bundle.datasetVersion !== this.data.datasetVersion ||
      bundle.profile.id !== id ||
      bundle.records.some((r) => r.fighterId !== id)
    )
      throw new Error("Fighter bundle identity or version mismatch.");
    signal.throwIfAborted();
    this.bundles.set(id, bundle);
    if (this.bundles.size > 32)
      this.bundles.delete(this.bundles.keys().next().value!);
    return bundle;
  }
  async summary(
    bundle: FighterBundle,
    signal: AbortSignal,
    trace?: Context,
    priority?: RequestPriority,
  ) {
    const ranked = this.data.fighters[bundle.profile.id];
    if (ranked) return ranked;
    if (bundle.media !== undefined) return fighterSummary(bundle, bundle.media);
    // Releases exported before embedded media use the shared manifest.
    if (!this.media) {
      const media = mediaSchema.parse(
        await this.json("media.json", signal, trace, priority),
      );
      if (media.datasetVersion !== this.data.datasetVersion)
        throw new Error("Media version mismatch.");
      this.media = media;
    }
    signal.throwIfAborted();
    return fighterSummary(bundle, this.media.fighters[bundle.profile.id]);
  }
}
