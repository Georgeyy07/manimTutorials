from manim import *
from pathlib import Path

# svg images work best

# Use a Path object and a raw string literal to avoid
# accidental escape sequences like "\U" in Windows paths.
home = Path(r"C:\Users\georg\OneDrive\Documents\ManimFiles\svgFolder")
class SVGs(Scene):
    def construct(self):
        svg_path = home / "youtube.svg"
        img = ImageMobject(f"{home}\\youtube.svg")

        icon = SVGMobject(str(svg_path))
        self.play(DrawBorderThenFill(icon))