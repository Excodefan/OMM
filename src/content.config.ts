import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// Limba = folderul (en/ sau ro/). Slug-ul = numele fișierului. Nu se mai repetă în frontmatter.
const posts = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdoc}', base: './src/content/posts' }),
  schema: z.object({
    title: z.string(),
    description: z.string().default(''),
    date: z.coerce.date(),
    category: z.string().default(''),
    draft: z.boolean().default(true),
    translationKey: z.string().optional(),
    readingMinutes: z.number().optional(), // opțional: dacă lipsește, se calculează automat
  }),
});

// Pagini editabile din Keystatic: about-en.mdoc, contact-ro.mdoc etc.
const pages = defineCollection({
  loader: glob({ pattern: '*.mdoc', base: './src/content/pages' }),
  schema: z.object({
    title: z.string().default(''),
    intro: z.string().default(''),
    email: z.string().optional(),
    linkedin: z.string().optional(),
    formKey: z.string().optional(),
  }),
});

// Lista de proiecte: projects-en.yaml / projects-ro.yaml
const projects = defineCollection({
  loader: glob({ pattern: 'projects-*.yaml', base: './src/content/pages' }),
  schema: z.object({
    intro: z.string().default(''),
    items: z.array(z.object({ name: z.string(), description: z.string().default(''), status: z.string().default('') })).default([]),
  }),
});

// Experiență: roluri + animații Career Story (experience-en.yaml / experience-ro.yaml)
const experience = defineCollection({
  loader: glob({ pattern: 'experience-*.yaml', base: './src/content/pages' }),
  schema: z.object({
    title: z.string().default(''),
    intro: z.string().default(''),
    items: z.array(z.object({
      role: z.string(), organization: z.string().default(''), period: z.string().default(''), location: z.string().default(''),
      text: z.string().default(''), areas: z.array(z.string()).default([]), story: z.string().default('none'), collapsed: z.boolean().default(false),
    })).default([]),
  }),
});

// Pagina de start: home-en.yaml / home-ro.yaml
const home = defineCollection({
  loader: glob({ pattern: 'home-*.yaml', base: './src/content/pages' }),
  schema: z.object({
    heroKicker: z.string().default(''),
    expTitle: z.string().default(''),
    expText: z.string().default(''),
    expCta: z.string().default(''),
    showProjects: z.boolean().default(false),
    stats: z.array(z.object({ value: z.string(), label: z.string().default('') })).default([]),
    heroTitle: z.string().default(''),
    heroText: z.string().default(''),
    heroPrimary: z.string().default(''),
    heroSecondary: z.string().default(''),
    aboutTitle: z.string().default(''),
    aboutText: z.string().default(''),
    aboutCta: z.string().default(''),
    writingTitle: z.string().default(''),
    writingText: z.string().default(''),
    writingCta: z.string().default(''),
    projectsTitle: z.string().default(''),
    projectsText: z.string().default(''),
    projectsNote: z.string().default(''),
    contactTitle: z.string().default(''),
    contactText: z.string().default(''),
    contactCta: z.string().default(''),
  }),
});

// Selected Reading: src/content/reading/{en,ro}/*.yaml (se adaugă din Keystatic → Selected Reading)
const reading = defineCollection({
  loader: glob({ pattern: '**/*.yaml', base: './src/content/reading' }),
  schema: z.object({
    title: z.string(),
    sourceName: z.string().default(''),
    sourceUrl: z.string().default(''),
    date: z.coerce.date(),
    sector: z.string().default('other'),
    summary: z.string().default(''),
    observation: z.string().default(''),
    draft: z.boolean().default(true),
  }),
});

export const collections = { posts, pages, projects, experience, home, reading };
