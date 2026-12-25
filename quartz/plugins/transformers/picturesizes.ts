import { Element, Root } from "hast"
import path from "path"
import sharp from "sharp"
import { visit } from "unist-util-visit"
import { BuildCtx } from "../../util/ctx"
import { FilePath, isAbsoluteURL, joinSegments, slugifyFilePath } from "../../util/path"
import { QuartzTransformerPlugin } from "../types"

const isLocalPictureWithoutSize = ({ tagName, properties }: Element) =>
  tagName === "img" &&
  typeof properties.src === "string" &&
  !isAbsoluteURL(properties.src) &&
  !/^\d+$/.test(String(properties.width))

const fileServedAt = (ctx: BuildCtx, served: string) =>
  ctx.allFiles.find((file) => slugifyFilePath(file as FilePath) === served)

/**
 * Writes the size of each picture into the page, so the browser keeps its place while it loads.
 * Without it, everything below jumps, and a link to a section lands far from it.
 * Runs after CrawlLinks, which makes `src` relative to the page.
 */
export const PictureSizes: QuartzTransformerPlugin = () => ({
  name: "PictureSizes",
  htmlPlugins(ctx) {
    const setSize = async (picture: Element, pageFolder: string) => {
      const served = path.posix.join(pageFolder, decodeURI(picture.properties.src as string))
      const file = fileServedAt(ctx, served)
      if (!file) return
      const { width, height } = await sharp(joinSegments(ctx.argv.directory, file)).metadata()
      Object.assign(picture.properties, { width, height })
    }
    return [
      () => async (tree: Root, page) => {
        const pictures: Element[] = []
        visit(tree, "element", (node) => {
          if (isLocalPictureWithoutSize(node)) pictures.push(node)
        })
        const pageFolder = path.posix.dirname(page.data.slug!)
        await Promise.all(pictures.map((picture) => setSize(picture, pageFolder)))
      },
    ]
  },
})
