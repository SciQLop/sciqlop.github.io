"""Python API reference: one panel per plotting example, from the pages' own code. Each example gets
a fresh panel over the pages' time window, so each picture shows that example alone."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from shotlib import GUIDE_SIZE, main_window, pump, run_blocks, save_panel, settle, tutorial_code  # noqa: E402

from SciQLop.user_api import TimeRange  # noqa: E402
from SciQLop.user_api.plot import create_plot_panel  # noqa: E402

WINDOW = TimeRange("2015-10-16T10:00", "2015-10-16T16:00")
KEEP_MESSAGE = {"b_plot.overlay.clear()": ""}
EXAMPLES = [  # (page, picture, how many of the blocks above it to run)
    ("Plotting", "api_plot_data", 2),
    ("Plotting", "api_plot_function", 1),
    ("Plotting", "api_waterfall", 1),
    ("Plots and graphs", "api_right_axis", 1),
    ("Plots and graphs", "api_overlay_message", 1),   # on the right-axis panel, see below
    ("Plots and graphs", "api_projection", 1),
    ("Virtual products and knobs", "api_virtual_product", 1),
]


def fresh_panel(ns: dict) -> dict:
    ns["p"] = create_plot_panel()
    ns["p"].time_range = WINDOW
    return ns


def shot(ns: dict, name: str, panel_key: str = "p") -> None:
    settle(ns[panel_key])
    pump(2)
    save_panel(ns[panel_key], f"Python API/screenshots/{name}.png")


def example(page: str, picture: str, count: int = 1) -> list[str]:
    return tutorial_code(page, KEEP_MESSAGE, before=picture)[-count:]


main_window(size=GUIDE_SIZE)
ns = run_blocks(example("Python API", "api_first_panel", 2), {})  # imports cheat sheet, a first panel
shot(ns, "api_first_panel")
for page, name, count in EXAMPLES:
    run_blocks(example(page, name, count), ns if name == "api_overlay_message" else fresh_panel(ns))
    shot(ns, name)
run_blocks(example("Plotting", "api_fluent"), ns)
shot(ns, "api_fluent", "panel")
