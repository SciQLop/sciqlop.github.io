import { QuartzComponent, QuartzComponentConstructor } from "./types"

const PICTURE = 'article img[src$=".png"]'

/** Click a screenshot to see it at full size; click again or press Esc to close. */
const ZoomPictures: QuartzComponent = () => null

ZoomPictures.css = `
${PICTURE} {
  cursor: zoom-in;
}
.zoomed-picture {
  max-width: 98vw;
  max-height: 98vh;
  padding: 0;
  border: none;
  background: transparent;
  cursor: zoom-out;
}
.zoomed-picture::backdrop {
  background: #000000cc;
}
.zoomed-picture img {
  display: block;
  max-width: 98vw;
  max-height: 98vh;
}
`

ZoomPictures.afterDOMLoaded = `
const openPicture = (picture) => {
  const dialog = document.createElement("dialog")
  dialog.className = "zoomed-picture"
  dialog.append(Object.assign(new Image(), { src: picture.src, alt: picture.alt }))
  dialog.addEventListener("click", () => dialog.close())
  dialog.addEventListener("close", () => dialog.remove())
  document.body.append(dialog)
  dialog.showModal()
}
const pictureOf = (event) => event.target.closest('${PICTURE}')
document.addEventListener("click", (event) => {
  const picture = pictureOf(event)
  if (picture) openPicture(picture)
})
document.addEventListener("keydown", (event) => {
  const picture = event.key === "Enter" && pictureOf(event)
  if (picture) openPicture(picture)
})
document.addEventListener("nav", () => {
  document.querySelectorAll('${PICTURE}').forEach((picture) => (picture.tabIndex = 0))
})
`

export default (() => ZoomPictures) satisfies QuartzComponentConstructor
