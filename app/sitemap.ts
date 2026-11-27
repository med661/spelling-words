export const dynamic = "force-static";

import type { MetadataRoute } from "next";
import { skills } from "@/lib/skills";
import { themes } from "@/lib/themes";
import { words } from "@/lib/words";

export default function sitemap(): MetadataRoute.Sitemap {
  const site = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";
  const pages = ["", "/skills", "/themes", "/practice", "/about", "/contact", "/privacy", "/terms"];
  return [
    ...pages.map((p) => ({ url: `${site}${p}` })),
    ...skills.map((s) => ({ url: `${site}/skills/${s.slug}` })),
    ...themes.map((t) => ({ url: `${site}/themes/${t.id}` })),
    ...words.map((w) => ({ url: `${site}/word/${w.slug}` })),
  ];
}
