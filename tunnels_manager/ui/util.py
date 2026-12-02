"""Small GTK helpers shared by the widgets."""

from __future__ import annotations

import sys

import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gtk


def set_clipboard(widget: Gtk.Widget, text: str) -> None:
    """Copy text using the clipboard of the display the widget is on."""
    clipboard = widget.get_clipboard()
    try:
        clipboard.set_text(text)
    except AttributeError:  # pragma: no cover - older PyGObject
        clipboard.set(text)


def clear_box(box: Gtk.Box) -> None:
    """Remove every child of a box."""
    child = box.get_first_child()
    while child is not None:
        following = child.get_next_sibling()
        box.remove(child)
        child = following


#: On macOS GTK tracks the pointer over windows that are not active, and showing a tooltip
#: orders its window to the front: hovering a window that sits behind another one raised
#: it. There, tooltips only work while the window is the active one.
TOOLTIPS_RAISE_WINDOW = sys.platform == "darwin"


def mute_tooltips(root: Gtk.Widget, muted: bool) -> None:
    """Switch off every tooltip under root, or switch back on the ones that have text."""
    pending = [root]
    while pending:
        widget = pending.pop()
        if muted:
            widget.set_has_tooltip(False)
        elif widget.get_tooltip_markup():
            widget.set_has_tooltip(True)
        child = widget.get_first_child()
        while child is not None:
            pending.append(child)
            child = child.get_next_sibling()
