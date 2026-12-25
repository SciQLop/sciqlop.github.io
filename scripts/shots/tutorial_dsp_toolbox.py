"""DSP toolbox tutorial: raw vs low-passed field, then the spectrogram virtual product."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from shotlib import GUIDE_SIZE, main_window, run_blocks, save_panel, settle, tutorial_code  # noqa: E402

from SciQLop.user_api import TimeRange  # noqa: E402

imports, lowpass, register, panel, helpers, spectrogram, *_ = tutorial_code("DSP toolbox")

main_window(size=GUIDE_SIZE)
ns = run_blocks([imports, lowpass, register, panel], {})
whole_event = ns["p"].time_range
ns["p"].time_range = TimeRange("2015-10-16T13:06:50", "2015-10-16T13:07:10")  # close enough to see the waves
settle(ns["p"])
save_panel(ns["p"], "dsp toolbox/dsp_lowpass.png")
ns["p"].time_range = whole_event
run_blocks([spectrogram], ns)
settle(ns["p"])
save_panel(ns["p"], "dsp toolbox/dsp_spectrogram.png")
