import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"
import { QuartzComponent } from "./quartz/components/types"
import { explorerSort } from "./navigation"

// components shared across all pages
export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [Component.PrevNext(), Component.ZoomPictures()],
  footer: Component.Footer({
    links: {
      GitHub: "https://github.com/SciQLop/SciQLop",
      "Issue Tracker": "https://github.com/SciQLop/SciQLop/issues",
      "Cite (Zenodo DOI)": "https://doi.org/10.5281/zenodo.7379012",
      Contact: "/Contact",
    },
  }),
}

const explorer = () => Component.Explorer({ title: "Contents", sortFn: explorerSort })

const exceptLanding = (component: QuartzComponent) =>
  Component.ConditionalRender({ component, condition: (page) => page.fileData.slug !== "index" })

// components for pages that display a single page (e.g. a single note)
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    exceptLanding(Component.Breadcrumbs()),
    exceptLanding(Component.ArticleTitle()),
    exceptLanding(Component.ContentMeta()),
    Component.TagList(),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    explorer(),
  ],
  right: [Component.DesktopOnly(Component.TableOfContents())],
}

// components for pages that display lists of pages  (e.g. tags or folders)
export const defaultListPageLayout: PageLayout = {
  beforeBody: [Component.Breadcrumbs(), Component.ArticleTitle(), Component.ContentMeta()],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.Darkmode() },
      ],
    }),
    explorer(),
  ],
  right: [],
}
