"""basic plotting/welcome.png: the welcome page, with the one card the tutorial asks to click."""
# needs: webengine
import os
import sys

from PySide6.QtCore import QRect

sys.path.insert(0, os.path.dirname(__file__))
from shotlib import READABLE_SIZE, Box, grab, main_window, pump, web_element_rect, web_view  # noqa: E402

mw = main_window(size=READABLE_SIZE)
welcome = mw.dock_manager.findDockWidget("Welcome")
welcome.toggleView(True)
welcome.raise_()
pump(15)  # the page loads the workspaces, templates and the plugin registry
web_view(welcome).page().runJavaScript("document.getElementById('news-dismiss')?.click()")
pump(1)
grab("basic plotting/welcome.png", [Box(web_element_rect(welcome, "#primary-actions > :nth-child(1)"))],
     crop=QRect(0, 0, READABLE_SIZE[0], 376))  # the cards; the workspaces below are for another page
