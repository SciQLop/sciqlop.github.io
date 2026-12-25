"""planetary_scene.png: the first example of the Planetary scenes guide (content/guides/).

Staged after the page's own code: a wide window, a light theme, a thicker orbit, and no legend, which covers the orbit
(reported 2026-12-25)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from shotlib import main_window, pump, run_blocks, save_panel, settle, tutorial_code  # noqa: E402

from SciQLop.user_api.plot._graphs import to_plottable  # noqa: E402

main_window(theme="light", size=(1200, 520))  # the orbit goes from dark blue to dark red
ns = run_blocks(tutorial_code("Planetary scenes"), {})
settle(ns["panel"], timeout=120)
scene_plot = ns["scene"].projection._get_impl_or_raise()
for pane in map(scene_plot.subplot, range(3)):
    pane.legend().set_visible(False)
orbit = to_plottable(ns["scene"]._trajectory_curves[0][0])  # the page's code drops the handle add_trajectory returns
orbit.line_width = 3
pump(1)
save_panel(ns["panel"], "planetary scenes/planetary_scene.png")
