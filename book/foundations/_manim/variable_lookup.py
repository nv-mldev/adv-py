"""Variable scope: local frame first, then the DEFINITION's global frame.

Companion to where_things_live.py / example_function.py. Demonstrates the
rule that trips people up: when a name isn't in the current frame, Python
does NOT look at the caller's frame (the frame just below it on the call
stack) — it looks at the global frame of the MODULE WHERE THE FUNCTION WAS
DEFINED. That's fixed at def-time, not at call-time.

    count = 10

    def outer():
        count = 99
        inner()          # calling inner() does not hand it outer's count

    def inner():
        print(count)     # inner's frame has no `count` -> skips OVER outer's
                          # frame entirely -> looks at the MODULE frame
                          # (where inner was defined) -> finds 10, not 99

Structured as separate BLOCKS, each on its own clean screen (full fade-out
between them) instead of one continuously busy canvas:

    Block 1 — module calls outer()          (just those two frames)
    Block 2 — outer() calls inner()          (just those two frames)
    Block 3 — inner() looks up `count`       (all three, only now at once)

Render (from the project root, inside the venv):
    manim -qh foundations/_manim/variable_lookup.py VariableLookup
Output mp4 lands under media/videos/... — copy it to foundations/_media/.
"""

from manim import *

MODULE_COLOR = "#2196F3"
OUTER_COLOR = "#9C27B0"
INNER_COLOR = "#4CAF50"
HIGHLIGHT = "#F44336"
MISS_COLOR = "#607D8B"
DIM = "#607D8B"


def make_frame(label: str, color, width=3.4, height=1.6):
    box = RoundedRectangle(corner_radius=0.12, width=width, height=height,
                             color=color, fill_color=color, fill_opacity=0.12)
    tag = Text(label, font_size=20, color=color, line_spacing=0.9)
    tag.next_to(box, UP, buff=0.2)
    return VGroup(box, tag)


class VariableLookup(Scene):
    """Name lookup follows the DEFINITION site, not the call stack — in blocks."""

    def construct(self) -> None:
        title = Text("Variable scope: where does a name get found?", font_size=40)
        subtitle = Text(
            "local frame first, then where the function was DEFINED",
            font_size=24, color=GREY,
        )
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        source_code = (
            "count = 10\n"
            "def outer():\n"
            "  count = 99\n"
            "  inner()\n"
            "def inner():\n"
            "  print(count)"
        )
        source = Text(source_code, font="monospace", font_size=24, line_spacing=1.0)
        self.play(Write(source))
        self.wait(1.2)
        self.play(source.animate.scale(0.6).to_corner(UL, buff=0.4))

        # ===============================================================
        # BLOCK 1 — module calls outer()
        # ===============================================================
        block1 = Text("Block 1 — module calls outer()", font_size=26, color=OUTER_COLOR)
        block1.to_edge(UP, buff=0.5)
        self.play(FadeIn(block1))

        module_frame = make_frame("MODULE frame", MODULE_COLOR, width=3.4)
        outer_frame = make_frame("outer()'s frame", OUTER_COLOR, width=3.0)
        pair1 = VGroup(module_frame, outer_frame).arrange(RIGHT, buff=2.2).move_to(DOWN * 0.3)

        module_var = Text("count = 10", font_size=24, color=MODULE_COLOR)
        module_var.move_to(module_frame[0].get_center())
        self.play(FadeIn(module_frame), FadeIn(module_var))
        self.wait(0.6)

        push_arrow1 = Arrow(module_frame.get_right(), outer_frame.get_left(),
                             color=OUTER_COLOR, buff=0.15, stroke_width=5)
        self.play(GrowArrow(push_arrow1))
        self.play(FadeIn(outer_frame))
        outer_var = Text("count = 99", font_size=24, color=OUTER_COLOR)
        outer_var.move_to(outer_frame[0].get_center())
        self.play(FadeIn(outer_var))
        self.wait(1.0)

        self.play(FadeOut(VGroup(block1, module_frame, module_var, outer_frame, outer_var, push_arrow1)))

        # ===============================================================
        # BLOCK 2 — outer() calls inner()
        # ===============================================================
        block2 = Text("Block 2 — outer() calls inner()", font_size=26, color=INNER_COLOR)
        block2.to_edge(UP, buff=0.5)
        self.play(FadeIn(block2))

        outer_frame2 = make_frame("outer()'s frame", OUTER_COLOR, width=3.0)
        inner_frame2 = make_frame("inner()'s frame", INNER_COLOR, width=3.0)
        pair2 = VGroup(outer_frame2, inner_frame2).arrange(RIGHT, buff=2.2).move_to(DOWN * 0.3)

        outer_var2 = Text("count = 99", font_size=24, color=OUTER_COLOR)
        outer_var2.move_to(outer_frame2[0].get_center())
        self.play(FadeIn(outer_frame2), FadeIn(outer_var2))
        self.wait(0.6)

        push_arrow2 = Arrow(outer_frame2.get_right(), inner_frame2.get_left(),
                             color=INNER_COLOR, buff=0.15, stroke_width=5)
        self.play(GrowArrow(push_arrow2))
        self.play(FadeIn(inner_frame2))
        empty_note = Text("empty — no `count` here", font_size=17, color=DIM)
        empty_note.move_to(inner_frame2[0].get_center())
        self.play(FadeIn(empty_note))
        self.wait(1.0)

        self.play(FadeOut(VGroup(
            block2, outer_frame2, outer_var2, inner_frame2, empty_note, push_arrow2,
        )))

        # ===============================================================
        # BLOCK 3 — inner() looks up `count`: all three, only now at once
        # ===============================================================
        block3 = Text("Block 3 — inner() looks up `count`", font_size=26, color=HIGHLIGHT)
        block3.to_edge(UP, buff=0.5)
        self.play(FadeIn(block3))

        module_frame3 = make_frame("MODULE frame\n(where inner is defined)", MODULE_COLOR, width=3.6)
        outer_frame3 = make_frame("outer()'s frame", OUTER_COLOR, width=3.0)
        inner_frame3 = make_frame("inner()'s frame", INNER_COLOR, width=3.0)
        row = VGroup(module_frame3, outer_frame3, inner_frame3)
        row.arrange(RIGHT, buff=1.6).move_to(DOWN * 0.2)

        module_var3 = Text("count = 10", font_size=22, color=MODULE_COLOR)
        module_var3.move_to(module_frame3[0].get_center())
        outer_var3 = Text("count = 99", font_size=22, color=OUTER_COLOR)
        outer_var3.move_to(outer_frame3[0].get_center())
        empty_note3 = Text("empty", font_size=17, color=DIM)
        empty_note3.move_to(inner_frame3[0].get_center())

        self.play(
            FadeIn(module_frame3), FadeIn(module_var3),
            FadeIn(outer_frame3), FadeIn(outer_var3),
            FadeIn(inner_frame3), FadeIn(empty_note3),
        )
        self.wait(0.6)

        status = Text("checks its own frame first...", font_size=22, color=HIGHLIGHT)
        status.to_edge(DOWN, buff=0.6)

        def say(text: str, color=WHITE):
            new_status = Text(text, font_size=22, color=color)
            new_status.to_edge(DOWN, buff=0.6)
            return Transform(status, new_status)

        own_ring = SurroundingRectangle(inner_frame3, color=HIGHLIGHT, buff=0.12)
        self.play(Create(own_ring), Write(status))
        self.wait(0.6)
        self.play(FadeOut(own_ring), say("...not there.", HIGHLIGHT))
        self.wait(0.5)

        # WRONG guess — band below the frames
        self.play(say("common guess: check the caller, outer()...", MISS_COLOR))
        wrong_arrow = Arrow(
            inner_frame3.get_bottom(), outer_frame3.get_bottom(),
            color=MISS_COLOR, buff=0.15, stroke_width=4, path_arc=-1.1,
        )
        self.play(GrowArrow(wrong_arrow))
        self.wait(0.5)
        cross = Cross(scale_factor=0.35, color=MISS_COLOR).move_to(wrong_arrow.get_center())
        self.play(FadeIn(cross), say("nope — Python never looks at the caller's frame", MISS_COLOR))
        self.wait(1.0)
        self.play(FadeOut(wrong_arrow), FadeOut(cross))

        # RIGHT path — band above the frames, arcing to the module
        self.play(say("it jumps straight to where inner() was DEFINED...", MODULE_COLOR))
        right_arrow = CurvedArrow(
            inner_frame3.get_top(), module_frame3.get_top(),
            color=MODULE_COLOR, angle=-1.3, stroke_width=5,
        )
        self.play(Create(right_arrow))
        self.play(
            module_var3.animate.set_color(HIGHLIGHT),
            module_frame3[0].animate.set_stroke(HIGHLIGHT, width=5),
            say("...the MODULE frame — found: count = 10", HIGHLIGHT),
        )
        self.wait(1.6)

        self.play(
            FadeOut(right_arrow), FadeOut(empty_note3), FadeOut(status), FadeOut(block3),
        )
        takeaway = Text(
            "scope follows where a function was DEFINED, not who called it",
            font_size=26, color=MODULE_COLOR,
        )
        takeaway.to_edge(DOWN, buff=0.5)
        self.play(Write(takeaway))
        self.wait(2.4)
