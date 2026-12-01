import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const entries = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/entries' }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    category: z.enum(['提示词', '技术', '面试', '论文', '工具', '金融', '生活', '电影']),
    tags: z.array(z.string()).default([]),
    draft: z.boolean().default(false),
    tts: z.boolean().default(false),
  }),
});

export const collections = { entries };
