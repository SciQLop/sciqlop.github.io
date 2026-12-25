"""Helpers shared by the shot scripts: window setup, waiting, capture, annotations.

Shot scripts run inside SciQLop (`sciqlop --batch`), so they use the public
SciQLop.user_api wherever it exists. Staging a GUI state the API does not cover
(opening a menu, typing in a search box) reaches into widgets here, in one place.
"""
from __future__ import annotations

import math
import os
import time
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import QCoreApplication, QPoint, QPointF, QRect, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen, QPolygonF
from PySide6.QtWidgets import QSplitter, QTreeView, QWidget

from SciQLop.user_api import themes
from SciQLop.user_api.gui import get_main_window

OUT = Path(os.environ.get("SHOTS_OUT", "."))
CONTENT = Path(__file__).resolve().parents[2] / "content"
WINDOW_SIZE = (1470, 923)  # logical px; 2940x1846 at scale 2, the size of the Mac shots
READABLE_SIZE = (1000, 640)  # for a page: shown in a 750 px column, the text of a wider window is unreadable
GUIDE_SIZE = (1200, 780)  # several plots, still readable in the page
ACCENT = QColor("#ff5a4e")


def pump(seconds: float = 0.5) -> None:
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        QCoreApplication.processEvents()
        time.sleep(0.01)


def wait_until(predicate, timeout: float = 30.0, what: str = "condition") -> None:
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        QCoreApplication.processEvents()
        if predicate():
            return
        time.sleep(0.02)
    raise TimeoutError(f"{what} not met after {timeout} s")


def open_jupyterlab() -> QWidget:
    """Open the JupyterLab dock and wait for Lab's page; needs `# needs: webengine`."""
    mw = get_main_window()
    mw.open_jupyterlab_widget()
    wait_until(lambda: mw.dock_manager.findDockWidget("SciQLop JupyterLab") is not None, timeout=120,
               what="the JupyterLab dock")
    pump(20)  # Lab's own page load
    return mw.dock_manager.findDockWidget("SciQLop JupyterLab")


def web_view(dock: QWidget):
    from PySide6.QtWebEngineWidgets import QWebEngineView
    return dock.findChildren(QWebEngineView)[0]


def toggle_lab_sidebar(dock: QWidget) -> None:
    """Ctrl+B, Lab's "toggle left area" shortcut. Clicking the side-bar tab doesn't work:
    Lumino tabs listen for pointer events, not clicks."""
    web_view(dock).page().runJavaScript(
        "document.activeElement.dispatchEvent(new KeyboardEvent('keydown',"
        " {key: 'b', code: 'KeyB', keyCode: 66, ctrlKey: true, bubbles: true}))")
    pump(1)


def web_element_rect(dock: QWidget, selector: str) -> QRect:
    """Window rect of the first element matching `selector` in the web page of `dock`."""
    found = []
    web_view(dock).page().runJavaScript(
        f"(r => [r.x, r.y, r.width, r.height].join(','))(document.querySelector({selector!r}).getBoundingClientRect())",
        0, found.append)
    wait_until(lambda: found, what=f"Lab element {selector}")
    x, y, w, h = map(float, found[0].split(","))  # a JS array would arrive empty
    origin = rect_in_window(web_view(dock)).topLeft()
    return QRect(origin.x() + int(x), origin.y() + int(y), int(w), int(h))


def tutorial_code(page: str, replace: dict[str, str] | None = None, before: str = "") -> list[str]:
    """The ```python blocks of the page named <page>.md anywhere under content/, in order. Shots run these, so a
    screenshot always shows what the tutorial's own code does. `replace` swaps placeholders
    (an image path, a file name) for values that exist on this machine. `before` keeps only the blocks
    above that picture, so [-1] is the example it illustrates."""
    import re
    [path] = CONTENT.rglob(f"{page}.md")
    text = path.read_text()
    if before:
        text = text[:text.index(f"![[{before}")]
    blocks = re.findall(r"^```python\n(.*?)^```", text, flags=re.S | re.M)
    for old, new in (replace or {}).items():
        blocks = [b.replace(old, new) for b in blocks]
    return blocks


def run_blocks(blocks: list[str], namespace: dict) -> dict:
    for block in blocks:
        exec(block, namespace)
        pump(0.3)
    return namespace


def main_window(theme: str = "dark", size: tuple[int, int] = WINDOW_SIZE):
    themes.apply_theme(theme)
    mw = get_main_window()
    mw.resize(*size)
    mw.show()
    pump(1.0)
    return mw


def settle(panel, timeout: float = 300) -> None:
    panel.settle(timeout=timeout)
    pump(0.5)


def set_labels(panel, labels: list[tuple[str, str]]) -> None:
    """(axis, text) per plot, in order. Spectrograms carry their data on "y2", the
    right-hand axis."""
    for plot, (axis, text) in zip(panel.plots, labels):
        plot.set_axis_label(axis, text)
    pump(0.3)


def save_panel(panel, name: str) -> Path:
    # Not panel.save(): it exports at logical size, half resolution on a HiDPI screen, and its
    # scale argument re-lays the panel out bigger instead (reported to SciQLop 2026-10-11).
    # A widget grab is what the screen shows. Go back to panel.save() once it honours the DPR.
    pump(0.5)
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if not panel._get_impl_or_raise().grab().save(str(path)):
        raise OSError(f"failed to save {path}")
    print("saved", path)
    return path


def select_in_inspector(text: str) -> None:
    """Select the Properties tree row showing `text`, as a click on it would."""
    from PySide6.QtCore import QItemSelectionModel
    from PySide6.QtWidgets import QTreeView
    from SciQLop.user_api.gui import show_inspector
    show_inspector()
    pump(0.5)
    view = get_main_window().properties_panel.findChild(QTreeView)
    view.expandAll()
    model = view.model()
    hits = model.match(model.index(0, 0), Qt.DisplayRole, text, 1, Qt.MatchExactly | Qt.MatchRecursive)
    if not hits:
        raise LookupError(f"no {text!r} row in the Properties tree")
    view.selectionModel().select(hits[0], QItemSelectionModel.ClearAndSelect | QItemSelectionModel.Rows)
    view.setCurrentIndex(hits[0])
    pump(1.0)


def side_tab(dock_title: str) -> QWidget:
    """The left side-bar button of an auto-hiding dock."""
    return get_main_window().dock_manager.findDockWidget(dock_title).sideTabWidget()


def collapse_dock(dock_title: str) -> None:
    dock = get_main_window().dock_manager.findDockWidget(dock_title)
    container = dock.autoHideDockContainer()
    if container is not None:
        container.collapseView(True)
    pump(0.5)


def new_panel_button() -> QWidget:
    from SciQLop.components.onboarding.backend.targets import resolve_add_panel_button
    return resolve_add_panel_button(get_main_window(), {})


def by_tooltip(title: str, root: QWidget | None = None) -> QWidget:
    """The visible widget whose rich tooltip starts with <b>title</b>."""
    root = root or get_main_window()
    for w in root.findChildren(QWidget):
        if w.isVisible() and w.toolTip().startswith(f"<b>{title}</b>"):
            return w
    raise LookupError(f"no visible widget with tooltip {title!r}")


def product_row(path: list[str], select: bool = True) -> QRect:
    """Reveal a product in the Products tree; its row's rectangle in window coordinates."""
    from PySide6.QtCore import QItemSelectionModel
    from SciQLop.components.onboarding.backend.targets import _expand_ancestors, find_index_by_path
    from SciQLop.user_api.gui import show_product_tree
    show_product_tree()
    pump(0.5)
    tree = next(t for t in get_main_window().productTree.findChildren(QTreeView) if t.isVisible())
    index = find_index_by_path(tree.model(), path)
    if index is None:
        raise LookupError(f"no product {'//'.join(path)!r} in the tree")
    _expand_ancestors(tree, index)
    tree.scrollTo(index)
    if select:
        tree.selectionModel().select(index, QItemSelectionModel.ClearAndSelect | QItemSelectionModel.Rows)
    pump(0.5)
    row = tree.visualRect(index)
    return QRect(tree.viewport().mapTo(get_main_window(), row.topLeft()), row.size())


def rect_in_window(widget: QWidget) -> QRect:
    mw = get_main_window()
    return QRect(widget.mapTo(mw, QPoint(0, 0)), QWidget.size(widget))  # panels redefine size()


def find(cls=QWidget, name: str | None = None, text: str | None = None,
         visible: bool = True, root: QWidget | None = None) -> QWidget:
    """The first child widget of the main window matching class, objectName and text."""
    root = root or get_main_window()
    for w in root.findChildren(cls):
        if visible and not w.isVisible():
            continue
        if name is not None and w.objectName() != name:
            continue
        if text is not None and getattr(w, "text", lambda: None)() != text:
            continue
        return w
    raise LookupError(f"no visible {cls.__name__} name={name!r} text={text!r}")


@dataclass
class Arrow:
    """A label at `label_at` with an arrow to `target` (a widget, a QRect or a QPoint),
    all in logical window coordinates."""
    target: object
    label: str
    label_at: tuple[float, float]
    box: bool = False


@dataclass(frozen=True)
class Box:
    """A frame around `target`, nothing else."""
    target: object


@dataclass(frozen=True)
class Drag:
    """A frame around `source` and an arrow from it to `target`, the label halfway."""
    source: object
    target: object
    label: str


def _target_rect(target) -> QRectF:
    if isinstance(target, QWidget):
        return QRectF(rect_in_window(target))
    if isinstance(target, QRect):
        return QRectF(target)
    return QRectF(QPointF(target), QPointF(target))


def _edge_point(rect: QRectF, toward: QPointF, margin: float = 6) -> QPointF:
    """Where a line from `toward` to the rect centre crosses the rect border, pulled out a little."""
    c = rect.center()
    dx, dy = toward.x() - c.x(), toward.y() - c.y()
    if dx == 0 and dy == 0:
        return c
    hw, hh = rect.width() / 2 + margin, rect.height() / 2 + margin
    s = min(hw / abs(dx) if dx else math.inf, hh / abs(dy) if dy else math.inf)
    return QPointF(c.x() + dx * s, c.y() + dy * s)


def _draw_arrow(p: QPainter, start: QPointF, end: QPointF) -> None:
    p.drawLine(start, end)
    angle = math.atan2(end.y() - start.y(), end.x() - start.x())
    size = 14
    head = QPolygonF([end,
                      QPointF(end.x() - size * math.cos(angle - 0.4), end.y() - size * math.sin(angle - 0.4)),
                      QPointF(end.x() - size * math.cos(angle + 0.4), end.y() - size * math.sin(angle + 0.4))])
    p.setBrush(ACCENT)
    p.drawPolygon(head)


def _accent_pen() -> QPen:
    return QPen(ACCENT, 2.5, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)


def _draw_box(p: QPainter, rect: QRectF) -> None:
    p.setPen(_accent_pen())
    p.setBrush(Qt.NoBrush)
    p.drawRoundedRect(rect.adjusted(-4, -4, 4, 4), 6, 6)


def _centered_label(p: QPainter, text: str, center: QPointF) -> QRectF:
    bounds = p.boundingRect(QRectF(0, 0, 600, 200), Qt.AlignLeft | Qt.AlignTop, text)
    bounds.moveCenter(center)
    _draw_label(p, bounds, text)
    return bounds


def _draw_drag(p: QPainter, drag: Drag) -> None:
    source, target = _target_rect(drag.source), _target_rect(drag.target).center()
    start = _edge_point(source, target, margin=10)
    _draw_box(p, source)
    _draw_arrow(p, start, target)
    _centered_label(p, drag.label, (start + target) / 2)


def _draw_labelled_arrow(p: QPainter, a: Arrow) -> None:
    rect = _target_rect(a.target)
    bounds = _centered_label(p, a.label, QPointF(*a.label_at))
    if a.box:
        _draw_box(p, rect)
    p.setPen(_accent_pen())
    _draw_arrow(p, _edge_point(bounds, rect.center(), margin=8),
                _edge_point(rect, bounds.center(), margin=10 if a.box else 6))


def annotate(pixmap, marks: list[Arrow | Box | Drag]) -> None:
    p = QPainter(pixmap)
    p.setRenderHint(QPainter.Antialiasing)
    font = QFont(p.font())
    font.setPointSizeF(15)
    font.setBold(True)
    p.setFont(font)
    for mark in marks:
        if isinstance(mark, Box):
            _draw_box(p, _target_rect(mark.target))
        elif isinstance(mark, Drag):
            _draw_drag(p, mark)
        else:
            _draw_labelled_arrow(p, mark)
    p.end()


def _draw_label(p: QPainter, bounds: QRectF, text: str) -> None:
    pad = 8
    bg = bounds.adjusted(-pad, -pad / 2, pad, pad / 2)
    path = QPainterPath()
    path.addRoundedRect(bg, 8, 8)
    p.fillPath(path, QColor(20, 20, 20, 210))
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(ACCENT, 2))
    p.drawPath(path)
    p.setPen(QColor("white"))
    p.drawText(bounds, Qt.AlignCenter, text)


def _catalog_index(tree: QTreeView, name: str):
    model = tree.model()
    mine = model.match(model.index(0, 0), Qt.DisplayRole, "My catalogues", 1, Qt.MatchStartsWith)
    if not mine:
        return None
    tree.expand(mine[0])
    found = model.match(model.index(0, 0, mine[0]), Qt.DisplayRole, name, 1, Qt.MatchStartsWith)
    return found[0] if found else None


def select_catalog(name: str) -> None:
    tree = get_main_window().catalogs_browser.findChildren(QTreeView)[0]
    wait_until(lambda: _catalog_index(tree, name) is not None, timeout=20, what=f"catalog {name!r} in the tree")
    tree.setCurrentIndex(_catalog_index(tree, name))
    pump(1)


def open_catalogs(select: str | None = None, widths: tuple[int, int] = (200, 360)) -> None:
    """Pin the Catalogs pane left of the panels: catalog tree, then event table, of these widths."""
    mw = get_main_window()
    dock = mw.dock_manager.findDockWidget("Catalogs")
    dock.toggleView(True)
    dock.setAutoHide(False)  # pinned: the panel shrinks beside it instead of hiding under it
    dock.raise_()
    pump(0.5)
    splitter = dock.dockAreaWidget().parentWidget()
    splitter.setSizes([sum(widths), splitter.width() - sum(widths)])
    mw.catalogs_browser.findChildren(QSplitter)[0].setSizes(widths)
    pump(1)
    if select:
        select_catalog(select)


def grab(name: str, marks: list[Arrow | Box | Drag] = (), crop: QRect | None = None) -> Path:
    """`crop` keeps only that part of the window, in logical window coordinates."""
    pump(0.5)
    pixmap = get_main_window().grab()
    if marks:
        annotate(pixmap, list(marks))
    if crop is not None:
        ratio = pixmap.devicePixelRatio()
        pixmap = pixmap.copy(QRect(crop.topLeft() * ratio, crop.size() * ratio))
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if not pixmap.save(str(path)):
        raise OSError(f"failed to save {path}")
    print("saved", path, pixmap.width(), "x", pixmap.height())
    return path
