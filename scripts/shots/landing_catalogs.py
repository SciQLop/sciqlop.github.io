"""sciqlop_catalogs.png: ACE around an ICME of July 2012, its events listed beside the plots."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from shotlib import grab, main_window, open_catalogs, pump, set_labels, settle  # noqa: E402

from SciQLop.user_api import TimeRange  # noqa: E402
from SciQLop.user_api.catalogs import catalogs  # noqa: E402
from SciQLop.user_api.plot import create_plot_panel  # noqa: E402

MFI, SWE = "speasy//cda//ACE//MAG//AC_H0_MFI//", "speasy//cda//ACE//SWEP//AC_H0_SWE//"
CATALOG = "Catalogs (cocat-rs)//ICMEs"

main_window(size=(1400, 760))
panel = create_plot_panel()
panel.zoom_limit_seconds = 7 * 86400
panel.time_range = TimeRange("2012-07-14T14:00", "2012-07-17T14:00")
for product in [MFI + "Magnitude", MFI + "BGSM", SWE + "Vp"]:
    panel.plot(product)
settle(panel)
catalogs.save(CATALOG, [("2012-07-15T06:20", "2012-07-17T04:00", {"type": "ICME"})])
panel.add_catalog_overlay(CATALOG, override_color="#60f1c40f")
open_catalogs("ICMEs")
pump(2)
set_labels(panel, [("y", "|B| [nT]"), ("y", "B GSM [nT]"), ("y", "Vp [km/s]")])
grab("sciqlop_catalogs.png")
