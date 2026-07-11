"""Mutable vs immutable: a name is an arrow, not a box.

Companion to variable_lookup.py / where_things_live.py. Demonstrates:

    A variable is not a box that holds a value. A variable is a NAME that
    points to an object on the heap. Assignment binds a name to an object;
    it does NOT copy the object.

    MUTABLE   — contents can change while identity (id()) stays the same:
                list, dict, set, custom objects/classes by default.
    IMMUTABLE — the object can never change once created; "changing" it
                always means building a NEW object and re-pointing the
                name: int, float, bool, str, tuple, frozenset.

Structured as separate BLOCKS (full fade-out between them), same pattern
as variable_lookup.py, to avoid clutter:

    Block 1 — assignment binds a name to an object (a = [1, 2, 3])
    Block 2 — MUTABLE: b = a, then b.append(4) — same id, both see it
    Block 3 — IMMUTABLE: y = x, then y = y + 1 — y gets a NEW id, x unchanged

Render (from the project root, inside the venv):
    manim -qh foundations/_manim/mutable_immutable.py MutableImmutable
Output mp4 lands under media/videos/... — copy it to foundations/_media/.
"""

from manim import *

NAME_COLOR = "#9C27B0"
HEAP_COLOR = "#FF9800"
ARROW_COLOR = "#FFC107"
MUTABLE_COLOR = "#4CAF50"
IMMUTABLE_COLOR = "#2196F3"
HIGHLIGHT = "#F44336"
DIM = "#607D8B"


def make_name_box(label: str, color=NAME_COLOR, width=1.6, height=1.0):
    box = RoundedRectangle(corner_radius=0.1, width=width, height=height,
                             color=color, fill_color=color, fill_opacity=0.15)
    tag = Text(label, font_size=26, color=color)
    tag.move_to(box.get_center())
    return VGroup(box, tag)


def make_heap_object(value: str, color=HEAP_COLOR, width=2.2, height=1.1):
    box = RoundedRectangle(corner_radius=0.15, width=width, height=height,
                             color=color, fill_color=color, fill_opacity=0.25)
    tag = Text(value, font_size=26, color=WHITE)
    tag.move_to(box.get_center())
    return VGroup(box, tag)


def ref_arrow(src, dst, color=ARROW_COLOR):
    start = src.get_right()
    end = dst.get_left()
    return Arrow(start, end, color=color, buff=0.15, stroke_width=5,
                 max_tip_length_to_length_ratio=0.15)


class MutableImmutable(Scene):
    """Names are arrows; mutable objects change in place, immutable ones don't."""

    def construct(self) -> None:
        title = Text("Mutable vs immutable", font_size=44)
        subtitle = Text(
            "a name is an ARROW, not a box — what happens when you change it?",
            font_size=24, color=GREY,
        )
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ===============================================================
        # BLOCK 1 — assignment binds a name to an object
        # ===============================================================
        block1 = Text("Block 1 — a name is an arrow to an object", font_size=26, color=NAME_COLOR)
        block1.to_edge(UP, buff=0.5)
        self.play(FadeIn(block1))

        code1 = Text("a = [1, 2, 3]", font="monospace", font_size=28)
        code1.next_to(block1, DOWN, buff=0.8)
        self.play(Write(code1))
        self.wait(0.5)

        name_a = make_name_box("a")
        name_a.move_to(LEFT * 3.5)
        obj_list = make_heap_object("[1, 2, 3]")
        obj_list.move_to(RIGHT * 2.0)

        self.play(FadeIn(name_a))
        self.play(GrowFromCenter(obj_list))
        arrow_a = ref_arrow(name_a, obj_list)
        self.play(GrowArrow(arrow_a))
        self.wait(0.6)

        note1 = Text(
            "assignment binds the name to the object — it does NOT copy it",
            font_size=22, color=NAME_COLOR,
        )
        note1.to_edge(DOWN, buff=0.6)
        self.play(Write(note1))
        self.wait(1.4)

        self.play(FadeOut(VGroup(block1, code1, name_a, obj_list, arrow_a, note1)))

        # ===============================================================
        # BLOCK 2 — MUTABLE: b = a, then b.append(4)
        # ===============================================================
        block2 = Text("Block 2 — MUTABLE: same object, contents change", font_size=26, color=MUTABLE_COLOR)
        block2.to_edge(UP, buff=0.5)
        self.play(FadeIn(block2))

        code2 = Text("a = [1, 2, 3]\nb = a\nb.append(4)", font="monospace", font_size=26, line_spacing=1.2)
        code2.next_to(block2, DOWN, buff=0.6)
        self.play(Write(code2))
        self.wait(0.4)

        name_a2 = make_name_box("a", MUTABLE_COLOR)
        name_a2.move_to(LEFT * 4.2 + DOWN * 1.0)
        name_b2 = make_name_box("b", MUTABLE_COLOR)
        name_b2.move_to(LEFT * 4.2 + DOWN * 2.4)
        obj_list2 = make_heap_object("[1, 2, 3]", MUTABLE_COLOR, width=2.6)
        obj_list2.move_to(RIGHT * 1.5 + DOWN * 1.7)

        self.play(FadeIn(name_a2))
        self.play(GrowFromCenter(obj_list2))
        arrow_a2 = ref_arrow(name_a2, obj_list2, MUTABLE_COLOR)
        self.play(GrowArrow(arrow_a2))
        self.wait(0.4)

        self.play(FadeIn(name_b2))
        arrow_b2 = ref_arrow(name_b2, obj_list2, MUTABLE_COLOR)
        self.play(GrowArrow(arrow_b2))
        same_id = Text("same id() — one object, two arrows", font_size=20, color=MUTABLE_COLOR)
        same_id.next_to(obj_list2, UP, buff=0.4)
        self.play(FadeIn(same_id))
        self.wait(0.8)
        self.play(FadeOut(same_id))

        # mutate in place — object contents change, identity doesn't
        new_obj = make_heap_object("[1, 2, 3, 4]", MUTABLE_COLOR, width=3.0)
        new_obj.move_to(obj_list2.get_center())
        self.play(Transform(obj_list2, new_obj), run_time=0.8)
        note2 = Text(
            "b.append(4) mutates the ONE object — a sees it too",
            font_size=22, color=MUTABLE_COLOR,
        )
        note2.to_edge(DOWN, buff=0.6)
        self.play(Write(note2))
        self.wait(1.6)

        self.play(FadeOut(VGroup(
            block2, code2, name_a2, name_b2, obj_list2, arrow_a2, arrow_b2, note2,
        )))

        # ===============================================================
        # BLOCK 3 — IMMUTABLE: y = x, then y = y + 1
        # ===============================================================
        block3 = Text("Block 3 — IMMUTABLE: changing means a NEW object", font_size=26, color=IMMUTABLE_COLOR)
        block3.to_edge(UP, buff=0.5)
        self.play(FadeIn(block3))

        code3 = Text("x = 256\ny = x\ny = y + 1", font="monospace", font_size=26, line_spacing=1.2)
        code3.next_to(block3, DOWN, buff=0.6)
        self.play(Write(code3))
        self.wait(0.4)

        name_x3 = make_name_box("x", IMMUTABLE_COLOR)
        name_x3.move_to(LEFT * 4.2 + DOWN * 1.0)
        name_y3 = make_name_box("y", IMMUTABLE_COLOR)
        name_y3.move_to(LEFT * 4.2 + DOWN * 2.4)
        obj_256 = make_heap_object("256", IMMUTABLE_COLOR, width=1.8)
        obj_256.move_to(RIGHT * 1.3 + DOWN * 1.0)

        self.play(FadeIn(name_x3))
        self.play(GrowFromCenter(obj_256))
        arrow_x3 = ref_arrow(name_x3, obj_256, IMMUTABLE_COLOR)
        self.play(GrowArrow(arrow_x3))
        self.wait(0.4)

        self.play(FadeIn(name_y3))
        arrow_y3 = ref_arrow(name_y3, obj_256, IMMUTABLE_COLOR)
        self.play(GrowArrow(arrow_y3))
        same_id3 = Text("same id() — both point at 256", font_size=20, color=IMMUTABLE_COLOR)
        same_id3.next_to(obj_256, UP, buff=0.4)
        self.play(FadeIn(same_id3))
        self.wait(0.8)
        self.play(FadeOut(same_id3))

        # y = y + 1 -> a BRAND NEW object 257, y re-points, x untouched
        self.play(FadeOut(arrow_y3))
        obj_257 = make_heap_object("257", IMMUTABLE_COLOR, width=1.8)
        obj_257.move_to(RIGHT * 1.3 + DOWN * 2.6)
        new_obj_label = Text("a NEW object", font_size=18, color=HIGHLIGHT)
        new_obj_label.next_to(obj_257, RIGHT, buff=0.3)
        self.play(GrowFromCenter(obj_257), FadeIn(new_obj_label))
        arrow_y3b = ref_arrow(name_y3, obj_257, HIGHLIGHT)
        self.play(GrowArrow(arrow_y3b))
        self.wait(0.5)

        note3 = Text(
            "y = y + 1 never touches 256 — y just points somewhere new; x is unchanged",
            font_size=22, color=IMMUTABLE_COLOR,
        )
        note3.to_edge(DOWN, buff=0.6)
        self.play(Write(note3))
        self.wait(1.8)

        self.play(FadeOut(VGroup(
            block3, code3, name_x3, name_y3, obj_256, obj_257,
            arrow_x3, arrow_y3b, new_obj_label, note3,
        )))

        # ---------------------------------------------------------------
        # Payoff
        # ---------------------------------------------------------------
        takeaway1 = Text(
            "MUTABLE — same id(), contents change in place (list, dict, set)",
            font_size=24, color=MUTABLE_COLOR,
        )
        takeaway2 = Text(
            "IMMUTABLE — \"changing\" makes a new object (int, float, str, tuple)",
            font_size=24, color=IMMUTABLE_COLOR,
        )
        takeaway1.move_to(UP * 0.4)
        takeaway2.next_to(takeaway1, DOWN, buff=0.4)
        self.play(Write(takeaway1))
        self.play(Write(takeaway2))
        self.wait(2.6)
