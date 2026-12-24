import { neighbours } from "../../navigation"
import { QuartzPluginData } from "../plugins/vfile"
import { FullSlug, resolveRelative } from "../util/path"
import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"

const PrevNext: QuartzComponent = ({ fileData, allFiles }: QuartzComponentProps) => {
  const here = fileData.slug as FullSlug
  const { previous, next } = neighbours(here, allFiles)
  const link = (page: QuartzPluginData, label: string, side: string) => (
    <a href={resolveRelative(here, page.slug!)} class={`internal ${side}`} data-no-popover="true">
      <small>{label}</small>
      <span>{page.frontmatter?.title}</span>
    </a>
  )
  if (!previous && !next) return null
  return (
    <nav class="prev-next" aria-label="Previous and next page">
      {previous && link(previous, "← Previous", "previous")}
      {next && link(next, "Next →", "next")}
    </nav>
  )
}

PrevNext.css = `
.prev-next {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  margin: 3rem 0 1rem;
}
.prev-next a.internal {
  display: flex;
  flex: 1 1 12rem;
  flex-direction: column;
  max-width: 50%;
  padding: 0.7rem 1rem;
  border: 1px solid var(--lightgray);
  border-radius: 8px;
  background-color: transparent;
  line-height: 1.5;
}
.prev-next a.internal:hover {
  border-color: var(--secondary);
}
.prev-next a.internal.next {
  margin-left: auto;
  text-align: right;
}
.prev-next small {
  color: var(--darkgray);
  font-weight: normal;
}
`

export default (() => PrevNext) satisfies QuartzComponentConstructor
