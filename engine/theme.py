"""
==========================================================
Math Rhyno Engine
Theme System
Version: 1.0
Compatible with:
- Python 3.13+
- Manim Community v0.20.1
==========================================================
"""

from manim import *

# ==========================================================
# COLORS
# ==========================================================

BACKGROUND = "#05060A"

WHITE_COLOR = "#FFFFFF"
BLACK_COLOR = "#000000"

BLUE = "#3B82F6"
CYAN = "#00E5FF"

GREEN = "#22C55E"

RED = "#EF4444"

YELLOW = "#FACC15"

ORANGE = "#F59E0B"

PURPLE = "#A855F7"

GRAY_100 = "#F3F4F6"
GRAY_200 = "#E5E7EB"
GRAY_300 = "#D1D5DB"
GRAY_400 = "#9CA3AF"
GRAY_500 = "#6B7280"
GRAY_700 = "#374151"

# ==========================================================
# TYPOGRAPHY
# ==========================================================

FONT = "Helvetica"

TITLE_SIZE = 58
SUBTITLE_SIZE = 42
BODY_SIZE = 30
SMALL_SIZE = 22

# ==========================================================
# STROKES
# ==========================================================

DEFAULT_STROKE = 6

# ==========================================================
# TIMINGS
# ==========================================================

VERY_FAST = 0.3
FAST = 0.7
NORMAL = 1.2
SLOW = 2
VERY_SLOW = 3

# ==========================================================
# TEXT HELPERS
# ==========================================================


def Title(text):

    obj = Text(
        text,
        font=FONT,
        font_size=TITLE_SIZE,
        weight=BOLD,
        color=WHITE,
    )

    obj.to_edge(UP)

    return obj


def Subtitle(text):

    return Text(
        text,
        font=FONT,
        font_size=SUBTITLE_SIZE,
        color=GRAY_200,
    )


def Body(text):

    return Text(
        text,
        font=FONT,
        font_size=BODY_SIZE,
        color=WHITE,
    )


# ==========================================================
# MATH HELPERS
# ==========================================================


def Equation(tex, scale=1.4):

    return MathTex(tex).scale(scale)


# ==========================================================
# BACKGROUND GRID
# ==========================================================


def Grid():

    return NumberPlane(

        x_range=[-8, 8, 1],

        y_range=[-5, 5, 1],

        background_line_style={

            "stroke_color": "#2A2A2A",

            "stroke_width": 1,

            "stroke_opacity": 0.35,

        },

    )


# ==========================================================
# GLOW
# ==========================================================


def Glow(radius=0.18, color=CYAN):

    return Circle(

        radius=radius,

        stroke_width=0,

        fill_color=color,

        fill_opacity=0.18,

    )


# ==========================================================
# BOXES
# ==========================================================


def SuccessBox(text):

    t = Body(text)

    box = SurroundingRectangle(

        t,

        color=GREEN,

        corner_radius=0.15,

        buff=0.3,

    )

    return VGroup(box, t)


def WarningBox(text):

    t = Body(text)

    box = SurroundingRectangle(

        t,

        color=ORANGE,

        corner_radius=0.15,

        buff=0.3,

    )

    return VGroup(box, t)


def ErrorBox(text):

    t = Body(text)

    box = SurroundingRectangle(

        t,

        color=RED,

        corner_radius=0.15,

        buff=0.3,

    )

    return VGroup(box, t)


# ==========================================================
# ENGINE CONSTANTS
# ==========================================================

FRAME_WIDTH = config.frame_width
FRAME_HEIGHT = config.frame_height

DEFAULT_WAIT = 1
