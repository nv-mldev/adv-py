"""Where-things-live MAP animation.

First of a two-part pair (see operation_flow.py for the second). This one is
a static map: it lays out the four regions a running program touches and
what each one holds, right after `x = 1` and `y = 2` have already run:

    * bytecode + PC   — the program counter points at CODE (the next
                        instruction), never at a data address.
    * FRAME (locals)  — named slots x/y/z, each holding an ARROW to an object.
    * OPERAND STACK   — the work table, also holding ARROWS (never objects).
    * HEAP            — where the objects (the actual values) live.

No execution happens here — that's operation_flow.py, which picks up this
same layout and runs `z = x + 5` through it.

Render (from the project root, inside the venv):
    manim -qh foundations/_manim/where_things_live.py WhereThingsLive
Output mp4 lands under media/videos/... — copy it to foundations/_media/.
"""

from manim import *

# --- Palette (shared with operation_flow.py) ---
PC_COLOR = "#2196F3"      # blue   — program counter / current instruction
SLOT_COLOR = "#9C27B0"    # purple — frame slots (named lockers)
STACK_COLOR = "#4CAF50"   # green  — operand-stack plates (the work table)
HEAP_COLOR = "#FF9800"    # orange — heap objects (the actual values)
ARROW_COLOR = "#FFC107"   # amber  — a reference (an arrow to an object)
DIM = "#607D8B"           # slate  — not-yet-run / done instructions


class WhereThingsLive(Scene):
    """A map of the four regions, right after x = 1; y = 2 have run."""

    def construct(self) -> None:
        # ---------------------------------------------------------------
        # Title card
        # ---------------------------------------------------------------
        title = Text("Where do things live?", font_size=48)
        subtitle = Text(
            "four regions, after  x = 1  and  y = 2",
            font_size=26,
            color=GREY,
        )
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ---------------------------------------------------------------
        # Source line at the very top
        # ---------------------------------------------------------------
        source = Tex(r"\texttt{x = 1\ \ \ y = 2\ \ \ z = x + 5}", font_size=30)
        source.to_edge(UP, buff=0.35)
        self.play(Write(source))

        # ===============================================================
        # REGION 1 — bytecode listing + program counter (far left)
        # ===============================================================
        code_title = Text("bytecode · CODE", font_size=18, color=PC_COLOR)
        instr_texts = [
            r"\texttt{LOAD\_FAST  x}",
            r"\texttt{LOAD\_CONST 5}",
            r"\texttt{BINARY\_OP  +}",
            r"\texttt{STORE\_FAST z}",
        ]
        instructions = VGroup(
            *[Tex(t, font_size=20, color=DIM) for t in instr_texts]
        )
        instructions.arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        instructions.to_edge(LEFT, buff=0.35).shift(UP * 0.1)
        code_title.next_to(instructions, UP, buff=0.35).align_to(instructions, LEFT)

        # The PC: a little triangle sitting on the next instruction to run.
        pc = Triangle(color=PC_COLOR, fill_opacity=1).scale(0.11)
        pc.rotate(-PI / 2)  # point right
        pc.next_to(instructions[0], LEFT, buff=0.18)

        self.play(FadeIn(code_title), LaggedStartMap(FadeIn, instructions, lag_ratio=0.2))
        self.play(FadeIn(pc))

        # ===============================================================
        # REGION 4 — the heap (centre): objects live here
        # ===============================================================
        heap_title = Text("HEAP · objects", font_size=18, color=HEAP_COLOR)
        heap_box = RoundedRectangle(
            corner_radius=0.1, width=1.9, height=5.0,
            color=HEAP_COLOR, stroke_opacity=0.5,
        )
        heap_box.move_to(RIGHT * 1.4 + DOWN * 0.15)
        heap_title.next_to(heap_box, UP, buff=0.15)

        def make_object(value: str, y: float) -> VGroup:
            circ = RoundedRectangle(
                corner_radius=0.35, width=0.95, height=0.7,
                color=HEAP_COLOR, fill_color=HEAP_COLOR, fill_opacity=0.3,
            )
            lbl = Tex(rf"\texttt{{{value}}}", font_size=30, color=WHITE)
            lbl.move_to(circ.get_center())
            grp = VGroup(circ, lbl)
            grp.move_to([heap_box.get_center()[0], y, 0])
            return grp

        # obj 1 and obj 2 already exist (from x = 1, y = 2 having run).
        obj1 = make_object("1", 1.35)
        obj2 = make_object("2", 0.25)
        self.play(Create(heap_box), FadeIn(heap_title))
        self.play(GrowFromCenter(obj1), GrowFromCenter(obj2))

        # ===============================================================
        # REGION 2 — the frame (left of heap): named slots hold arrows
        # ===============================================================
        frame_title = Text("FRAME · locals", font_size=18, color=SLOT_COLOR)
        frame_box = RoundedRectangle(
            corner_radius=0.1, width=1.75, height=3.4,
            color=SLOT_COLOR, stroke_opacity=0.5,
        )
        frame_box.move_to(LEFT * 2.7 + DOWN * 0.05)
        frame_title.next_to(frame_box, UP, buff=0.15)

        def make_slot(name: str, y: float) -> VGroup:
            rect = RoundedRectangle(
                corner_radius=0.06, width=1.05, height=0.62,
                color=SLOT_COLOR, fill_color=SLOT_COLOR, fill_opacity=0.15,
            )
            rect.move_to([frame_box.get_center()[0] + 0.15, y, 0])
            tag = Tex(rf"\texttt{{{name}}}", font_size=26, color=SLOT_COLOR)
            tag.next_to(rect, LEFT, buff=0.12)
            return VGroup(rect, tag)

        slot_x = make_slot("x", 1.35)
        slot_y = make_slot("y", 0.25)
        slot_z = make_slot("z", -0.85)  # empty — z hasn't been assigned yet
        slots = VGroup(slot_x, slot_y, slot_z)
        self.play(Create(frame_box), FadeIn(frame_title))
        self.play(LaggedStartMap(FadeIn, slots, lag_ratio=0.2))

        def ref_arrow(src, dst, from_left: bool = False) -> Arrow:
            """Amber arrow = a reference. from_left: src sits right of dst."""
            start = src[0].get_left() if from_left else src[0].get_right()
            end = dst[0].get_right() if from_left else dst[0].get_left()
            return Arrow(
                start, end, color=ARROW_COLOR, buff=0.08,
                stroke_width=4, max_tip_length_to_length_ratio=0.18,
            )

        # x and y already point at their objects (slot -> heap, pointing right).
        arr_x = ref_arrow(slot_x, obj1)
        arr_y = ref_arrow(slot_y, obj2)
        self.play(GrowArrow(arr_x), GrowArrow(arr_y))
        self.wait(0.6)

        # ===============================================================
        # REGION 3 — the operand stack (right of heap): the work table
        # ===============================================================
        stack_title = Text("operand stack · work table", font_size=18, color=STACK_COLOR)
        base = Line(LEFT * 0.85, RIGHT * 0.85, color=GREY)
        base.move_to(RIGHT * 5.6 + DOWN * 1.9)
        stack_title.next_to(base, DOWN, buff=0.2)
        empty_note = Text("(empty right now)", font_size=16, color=DIM)
        empty_note.next_to(base, UP, buff=0.3)
        self.play(Create(base), FadeIn(stack_title))
        self.play(FadeIn(empty_note))
        self.wait(0.8)

        # ===============================================================
        # PAYOFF — label each region's role, one at a time
        # ===============================================================
        code_ring = SurroundingRectangle(VGroup(code_title, instructions), color=PC_COLOR, buff=0.15)
        code_note = Text("PC points into CODE\nnever at an object", font_size=18, color=PC_COLOR, line_spacing=0.8)
        code_note.next_to(code_ring, DOWN, buff=0.25)
        self.play(Create(code_ring), FadeIn(code_note))
        self.wait(1.3)
        self.play(FadeOut(code_ring), FadeOut(code_note))

        frame_ring = SurroundingRectangle(VGroup(frame_title, frame_box), color=SLOT_COLOR, buff=0.1)
        frame_note = Text("names hold ARROWS,\nnot objects", font_size=18, color=SLOT_COLOR, line_spacing=0.8)
        frame_note.next_to(frame_ring, DOWN, buff=0.25)
        self.play(Create(frame_ring), FadeIn(frame_note))
        self.wait(1.3)
        self.play(FadeOut(frame_ring), FadeOut(frame_note))

        stack_ring = SurroundingRectangle(VGroup(stack_title, base, empty_note), color=STACK_COLOR, buff=0.15)
        stack_note = Text("a work table —\nalso holds ARROWS", font_size=18, color=STACK_COLOR, line_spacing=0.8)
        stack_note.next_to(stack_ring, UP, buff=0.25)
        self.play(Create(stack_ring), FadeIn(stack_note))
        self.wait(1.3)
        self.play(FadeOut(stack_ring), FadeOut(stack_note))

        heap_ring = SurroundingRectangle(VGroup(heap_title, heap_box), color=HEAP_COLOR, buff=0.15)
        heap_note = Text("the actual OBJECTS\nlive here", font_size=18, color=HEAP_COLOR, line_spacing=0.8)
        heap_note.next_to(heap_ring, DOWN, buff=0.25)
        self.play(Create(heap_ring), FadeIn(heap_note))
        self.wait(1.3)
        self.play(FadeOut(heap_ring), FadeOut(heap_note))

        # ---------------------------------------------------------------
        # Summary line
        # ---------------------------------------------------------------
        takeaway = Text(
            "code, names, and the work table hold arrows · objects live on the heap",
            font_size=22, color=ARROW_COLOR,
        )
        takeaway.to_edge(DOWN, buff=0.25)
        self.play(Write(takeaway))
        self.wait(2.5)
