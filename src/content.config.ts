import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const notes = defineCollection({
  loader: glob({ pattern: "**/*.mdx", base: "./src/content/notes" }),
  schema: z.object({
    title: z.string(),
    date: z.string(),
    tag: z.string(),
    summary: z.string(),
    repo: z.string(),
    repoUrl: z.string(),
    readTime: z.string(),
  }),
});

export const collections = { notes };
