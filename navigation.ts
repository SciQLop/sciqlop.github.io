import { QuartzPluginData } from "./quartz/plugins/vfile"

/** Order of the menu, of the section pages and of the previous/next links. Pages left out come last, by title. */
export const readingOrder = [
  "install",
  "how-do-i",
  "tutorials/index",
  "tutorials/Basic-Plotting-Workflow",
  "tutorials/Catalogs",
  "tutorials/plot-templates",
  "tutorials/virtual-products",
  "tutorials/Batch-quick-looks",
  "guides/index",
  "guides/Keyboard-and-mouse",
  "guides/Workspaces-and-plugins",
  "guides/AI-assistant",
  "guides/Planetary-scenes",
  "guides/Graphic-primitives",
  "guides/Annotation-layers",
  "guides/DSP-toolbox",
  "guides/2D-histograms",
  "reference/index",
  "reference/Python-API/index",
  "reference/Python-API/Python-API",
  "reference/Python-API/Panels",
  "reference/Python-API/Plotting",
  "reference/Python-API/Plots-and-graphs",
  "reference/Python-API/Virtual-products-and-knobs",
  "reference/Python-API/Analysis-tools",
  "reference/Python-API/Magics-and-tracing",
  "reference/Python-API/Threading-and-common-errors",
  "reference/Template-format",
  "troubleshooting",
  "Gallery",
  "whats-new",
  "Teaching",
  "workshlops/index",
  "workshlops/Workshlop-2026",
  "workshlops/Workshlop-2025",
  "Ecosystem",
  "under-the-hood",
  "Contact",
]

const rank = (page: QuartzPluginData) => {
  const i = readingOrder.indexOf(page.slug ?? "")
  return i < 0 ? readingOrder.length : i
}

export const byReadingOrder = (a: QuartzPluginData, b: QuartzPluginData) =>
  rank(a) - rank(b) || (a.frontmatter?.title ?? "").localeCompare(b.frontmatter?.title ?? "")

// The Explorer sends its sort function to the browser as text, where nothing of this file exists:
// new Function() writes the list into that text.
export const explorerSort = new Function(
  "a",
  "b",
  `const order = ${JSON.stringify(readingOrder)}
   const last = order.length
   const ra = order.indexOf(a.slug)
   const rb = order.indexOf(b.slug)
   return (ra < 0 ? last : ra) - (rb < 0 ? last : rb) || a.displayName.localeCompare(b.displayName)`,
) as (a: { slug: string; displayName: string }, b: { slug: string; displayName: string }) => number

const isLesson = (slug: string) =>
  /^(tutorials|guides|reference)\//.test(slug) && !slug.endsWith("/index")

/** The pages before and after this one, among the tutorials, guides and reference pages. */
export function neighbours(slug: string, allFiles: QuartzPluginData[]) {
  const published = new Map(allFiles.map((f) => [f.slug as string, f]))
  const path = readingOrder.filter((s) => isLesson(s) && published.has(s))
  const i = path.indexOf(slug)
  const pageAt = (n: number) => (i < 0 ? undefined : published.get(path[n]))
  return { previous: pageAt(i - 1), next: pageAt(i + 1) }
}
