"""Reference counting: every object keeps a count of how many arrows point at it.

Companion to mutable_immutable.py / variable_lookup.py. Demonstrates:

    Python's main cleanup mechanism is REFERENCE COUNTING: every object
    keeps a count of how many references point to it. Bind a new name ->
    count goes up. A name goes away (reassigned, del'd, frame pops) ->
    count goes down. When the count hits zero, nothing can reach the
    object, so it's freed immediately.

Structured as separate BLOCKS (full fade-out between them):

    Block 1 — obj = [1, 2, 3]              refcount 0 -> 1
    Block 2 — b = obj                      refcount 1 -> 2
    Block 3 — del b                        refcount 2 -> 1
    Block 4 — obj = None                   refcount 1 -> 0 -> FREED

Render (from the project root, inside the venv):
    manim -qh foundations/_manim/refcounting.py RefCounting
Output mp4 lands under media/videos/... — copy it to foundations/_media/.
"""

from manim import *

NAME_COLOR = "#9C27B0"
HEAP_COLOR = "#FF9800"
ARROW_COLOR = "#FFC107"
COUNT_COLOR = "#4CAF50"
HIGHLIGHT = "#F44336"
DIM = "#607D8B"


def make_name_box(label: str, color=NAME_COLOR, width=1.6, height=1.0):
    box = RoundedRectangle(corner_radius=0.1, width=width, height=height,
                             color=color, fill_color=color, fill_opacity=0.15)
    tag = Text(label, font_size=26, color=color)
    tag.move_to(box.get_center())
    return VGroup(box, tag)


def make_heap_object(value: str, color=HEAP_COLOR, width=2.6, height=1.1):
    box = RoundedRectangle(corner_radius=0.15, width=width, height=height,
                             color=color, fill_color=color, fill_opacity=0.25)
    tag = Text(value, font_size=26, color=WHITE)
    tag.move_to(box.get_center())
    return VGroup(box, tag)


def make_badge(count: int, color=COUNT_COLOR):
    circ = Circle(radius=0.32, color=color, fill_color=color, fill_opacity=0.35, stroke_width=3)
    num = Text(str(count), font_size=24, color=WHITE)
    num.move_to(circ.get_center())
    return VGroup(circ, num)


def ref_arrow(src, dst, color=ARROW_COLOR):
    return Arrow(src.get_right(), dst.get_left(), color=color, buff=0.15,
                 stroke_width=5, max_tip_length_to_length_ratio=0.15)


class RefCounting(Scene):
    """Reference counting: bind -> count up, unbind -> count down, zero -> freed."""

    def construct(self) -> None:
        title = Text("Reference counting", font_size=44)
        subtitle = Text(
            "every object counts how many arrows point at it",
            font_size=24, color=GREY,
        )
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        # Heap object stays in the same place across all four blocks.
        obj_pos = RIGHT * 1.8
        badge_pos = obj_pos + RIGHT * 1.9 + UP * 0.75

        # ===============================================================
        # BLOCK 1 — obj = [1, 2, 3]   refcount 0 -> 1
        # ===============================================================
        block1 = Text("Block 1 — obj = [1, 2, 3]", font_size=26, color=NAME_COLOR)
        block1.to_edge(UP, buff=0.5)
        self.play(FadeIn(block1))

        code1 = Text("obj = [1, 2, 3]", font="monospace", font_size=28)
        code1.next_to(block1, DOWN, buff=0.7)
        self.play(Write(code1))

        heap_obj = make_heap_object("[1, 2, 3]")
        heap_obj.move_to(obj_pos)
        badge = make_badge(0)
        badge.move_to(badge_pos)
        self.play(GrowFromCenter(heap_obj), FadeIn(badge))
        self.wait(0.4)

        name_obj = make_name_box("obj")
        name_obj.move_to(LEFT * 4.0)
        self.play(FadeIn(name_obj))
        arrow_obj = ref_arrow(name_obj, heap_obj)
        new_badge = make_badge(1)
        new_badge.move_to(badge_pos)
        self.play(GrowArrow(arrow_obj), Transform(badge, new_badge))
        note1 = Text("bind a new name -> refcount goes UP", font_size=22, color=COUNT_COLOR)
        note1.to_edge(DOWN, buff=0.6)
        self.play(Write(note1))
        self.wait(1.4)

        self.play(FadeOut(VGroup(block1, code1, note1)))

        # ===============================================================
        # BLOCK 2 — b = obj   refcount 1 -> 2
        # ===============================================================
        block2 = Text("Block 2 — b = obj", font_size=26, color=NAME_COLOR)
        block2.to_edge(UP, buff=0.5)
        self.play(FadeIn(block2))

        code2 = Text("b = obj", font="monospace", font_size=28)
        code2.next_to(block2, DOWN, buff=0.7)
        self.play(Write(code2))

        name_b = make_name_box("b")
        name_b.move_to(LEFT * 4.0 + DOWN * 1.6)
        self.play(FadeIn(name_b))
        arrow_b = ref_arrow(name_b, heap_obj)
        new_badge2 = make_badge(2)
        new_badge2.move_to(badge_pos)
        self.play(GrowArrow(arrow_b), Transform(badge, new_badge2))
        note2 = Text("another name, same object -> refcount goes UP again", font_size=22, color=COUNT_COLOR)
        note2.to_edge(DOWN, buff=0.6)
        self.play(Write(note2))
        self.wait(1.4)

        self.play(FadeOut(VGroup(block2, code2, note2)))

        # ===============================================================
        # BLOCK 3 — del b   refcount 2 -> 1
        # ===============================================================
        block3 = Text("Block 3 — del b", font_size=26, color=NAME_COLOR)
        block3.to_edge(UP, buff=0.5)
        self.play(FadeIn(block3))

        code3 = Text("del b", font="monospace", font_size=28)
        code3.next_to(block3, DOWN, buff=0.7)
        self.play(Write(code3))
        self.wait(0.3)

        new_badge3 = make_badge(1)
        new_badge3.move_to(badge_pos)
        self.play(FadeOut(name_b), FadeOut(arrow_b), Transform(badge, new_badge3))
        note3 = Text("a name goes away -> refcount goes DOWN", font_size=22, color=HIGHLIGHT)
        note3.to_edge(DOWN, buff=0.6)
        self.play(Write(note3))
        self.wait(1.4)

        self.play(FadeOut(VGroup(block3, code3, note3)))

        # ===============================================================
        # BLOCK 4 — obj = None   refcount 1 -> 0 -> FREED
        # ===============================================================
        block4 = Text("Block 4 — obj = None", font_size=26, color=NAME_COLOR)
        block4.to_edge(UP, buff=0.5)
        self.play(FadeIn(block4))

        code4 = Text("obj = None", font="monospace", font_size=28)
        code4.next_to(block4, DOWN, buff=0.7)
        self.play(Write(code4))
        self.wait(0.3)

        # obj re-points to None; the list loses its last reference.
        new_badge4 = make_badge(0, HIGHLIGHT)
        new_badge4.move_to(badge_pos)
        self.play(FadeOut(arrow_obj), Transform(badge, new_badge4))
        zero_note = Text("refcount hits ZERO — nothing can reach it", font_size=22, color=HIGHLIGHT)
        zero_note.next_to(heap_obj, UP, buff=0.9)
        self.play(FadeIn(zero_note))
        self.wait(0.8)

        freed_label = Text("FREED", font_size=30, color=HIGHLIGHT)
        freed_label.move_to(heap_obj.get_center())
        self.play(
            heap_obj.animate.set_opacity(0.15),
            FadeOut(zero_note),
        )
        self.play(FadeIn(freed_label), Flash(heap_obj.get_center(), color=HIGHLIGHT, line_length=0.5))
        self.wait(0.6)

        note4 = Text("freed IMMEDIATELY — the instant the count hits zero", font_size=22, color=HIGHLIGHT)
        note4.to_edge(DOWN, buff=0.6)
        self.play(Write(note4))
        self.wait(1.8)

        self.play(FadeOut(VGroup(
            block4, code4, code1, name_obj, heap_obj, badge, freed_label, note4,
        )))

        # ---------------------------------------------------------------
        # Payoff
        # ---------------------------------------------------------------
        takeaway = Text(
            "bind a name -> count up · a name goes away -> count down · zero -> freed instantly",
            font_size=24, color=COUNT_COLOR,
        )
        self.play(Write(takeaway))
        self.wait(2.4)
