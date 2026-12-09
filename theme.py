"""
UI theme for the Trip Management System.

This file only controls how things LOOK (colors, fonts, table style).
It does not touch the database or any application logic.
"""

import os
import customtkinter as ctk
from tkinter import ttk

# ---------------------------------------------------------
# DESIGN TOKENS
# ---------------------------------------------------------
PRIMARY = "#0E7490"        # ocean teal
PRIMARY_DARK = "#155E75"
PRIMARY_LIGHT = "#E0F2F7"
ACCENT = "#F97316"         # sunset orange
BACKGROUND = "#EEF2F7"
CARD = "#FFFFFF"
BORDER = "#DDE5EE"
TEXT = "#0F172A"
MUTED = "#64748B"

SUCCESS = "#15803D"
WARNING = "#D97706"
DANGER = "#DC2626"
DANGER_HOVER = "#B91C1C"
NEUTRAL = "#64748B"        # secondary / back / cancel buttons
NEUTRAL_HOVER = "#475569"

FONT = "Segoe UI"          # Windows default UI font

THEME_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "trip_theme.json"
)


def apply_theme():
    """Call once, before the main window is created."""
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme(THEME_FILE)


def style_treeview():
    """Modern look for every ttk.Treeview / ttk.Scrollbar."""

    style = ttk.Style()

    try:
        style.theme_use("clam")
    except Exception:
        pass

    style.configure(
        "Treeview",
        background=CARD,
        fieldbackground=CARD,
        foreground=TEXT,
        rowheight=28,
        borderwidth=0,
        font=(FONT, 11)
    )

    style.configure(
        "Treeview.Heading",
        background=PRIMARY,
        foreground="#FFFFFF",
        relief="flat",
        borderwidth=0,
        padding=(8, 8),
        font=(FONT, 11, "bold")
    )

    style.map(
        "Treeview.Heading",
        background=[("active", PRIMARY_DARK)]
    )

    style.map(
        "Treeview",
        background=[("selected", PRIMARY_LIGHT)],
        foreground=[("selected", PRIMARY_DARK)]
    )

    style.configure(
        "Vertical.TScrollbar",
        background="#B6C2D1",
        troughcolor=BACKGROUND,
        bordercolor=BACKGROUND,
        arrowcolor=MUTED,
        relief="flat"
    )
