import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const notes = defineCollection({
  loader: glob({ pattern: "**/*.mdx", base: "./src/content/notes" }),
  schema: z.object({
    title: z.string(),
    date: z.string(),
    tag: z.string(),
    project: z.string(),
    projectSlug: z.string(),
    part: z.number(),
    summary: z.string(),
    repo: z.string(),
    repoUrl: z.string(),
    readTime: z.string(),
    question: z.string(),
    baseline: z.string(),
    whatBroke: z.string(),
    whatChanges: z.string(),
  }),
});

export const collections = { notes };
