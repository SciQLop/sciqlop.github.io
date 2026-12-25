"""The catalog-tab screenshots of the Catalogs tutorial (content/tutorials/catalogs/)."""
import os
import sys

from PySide6.QtCore import QItemSelectionModel, QRect, Qt
from PySide6.QtWidgets import QTableView

sys.path.insert(0, os.path.dirname(__file__))
from mms import DIS_FAST, FGM_SRVY_GSM  # noqa: E402
from shotlib import (Box, by_tooltip, grab, main_window, open_catalogs, pump, rect_in_window,  # noqa: E402
                     select_catalog, set_labels, settle)

from SciQLop.user_api import TimeRange  # noqa: E402
from SciQLop.user_api.catalogs import catalogs  # noqa: E402
from SciQLop.user_api.plot import create_plot_panel  # noqa: E402

CATALOG = "Catalogs (cocat-rs)//MP crossings"
VIEW = TimeRange("2015-10-16T12:50", "2015-10-16T13:15")
ROUGH = ("2015-10-16T13:03:00", "2015-10-16T13:05:30")
PRECISE = ("2015-10-16T13:04:05", "2015-10-16T13:04:55")
MORE = [("2015-10-16T12:58:00", "2015-10-16T12:59:45"), ("2015-10-16T13:05:30", "2015-10-16T13:06:40")]
LABELS = [("y2", "Ion energy [eV]"), ("y", "B GSM [nT]"), ("y", "Ni [cm⁻³]"), ("y", "Vi GSE [km/s]")]
SUB = "catalogs/"

SIZE = (1400, 800)  # the event table beside a panel, whose time bar needs 790 px
WIDE = (1800, 1000)  # in Edit mode, the time bar needs the width

mw = main_window(size=SIZE)
panel = create_plot_panel()
panel.time_range = VIEW
for product in ["mms1_dis_energyspectr_omni_fast", None, "mms1_dis_numberdensity_fast", "mms1_dis_bulkv_gse_fast"]:
    panel.plot(DIS_FAST + product if product else FGM_SRVY_GSM)
settle(panel)
browser = mw.catalogs_browser
table = browser.findChildren(QTableView)[0]


def time_bar() -> QRect:
    return rect_in_window(by_tooltip("Catalog interaction mode").parentWidget())


def shot(name):
    """The window down to the time bar, which these pictures are not about. In View mode: the longer
    bars of the other modes make the panel wider than its place."""
    panel.catalog_mode = "view"
    set_labels(panel, LABELS)
    pump(0.5)
    grab(SUB + name, crop=QRect(0, 0, mw.width(), time_bar().top()))


def shot_of_time_bar(name):
    mw.resize(*WIDE)
    pump(1)
    bar, mode = time_bar(), by_tooltip("Catalog interaction mode")
    label = rect_in_window(mode)
    choice = mode.parentWidget().childAt(mode.geometry().right() + 20, mode.geometry().center().y())
    left = rect_in_window(panel._get_impl_or_raise()).left()
    grab(SUB + name, [Box(label.united(rect_in_window(choice)))],
         crop=QRect(left, bar.top() - 160, mw.width() - left, bar.height() + 170))
    mw.resize(*SIZE)
    open_catalogs()


open_catalogs()

catalogs.save(CATALOG, [])
pump(1)
select_catalog("MP crossings")
shot("catalog_view_with_data.png")

panel.add_catalog_overlay(CATALOG)
panel.catalog_mode = "edit"
pump(1)
shot_of_time_bar("catalog_view_config.png")

catalogs.save(CATALOG, [ROUGH])
pump(2)
shot("one_event.png")

panel.time_range = TimeRange("2015-10-16T13:03:30", "2015-10-16T13:05:30")
catalogs.save(CATALOG, [PRECISE])
settle(panel)
shot("one_event_zoomed.png")

panel.time_range = VIEW
catalogs.save(CATALOG, [PRECISE, *MORE])
settle(panel)
shot("three_events.png")

panel.catalog_mode = "jump"
pump(1)
table.sortByColumn(0, Qt.AscendingOrder)
table.selectionModel().setCurrentIndex(table.model().index(0, 0),
                                       QItemSelectionModel.ClearAndSelect | QItemSelectionModel.Rows)
pump(1)
settle(panel)
print("jumped to", panel.time_range)
shot("jump_one_event.png")
