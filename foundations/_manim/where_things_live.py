"""Where-things-live animation for `z = x + 5`.

Companion to operand_stack.py. Shows all four regions of a running program at
once and makes the "which region holds what" split visible:

    * bytecode + PC   — the program counter points at CODE (the next
                        instruction), never at a data address.
    * FRAME (locals)  — named slots x/y/z, each holding an ARROW to an object.
    * OPERAND STACK   — the work table, also holding ARROWS (never objects).
    * HEAP            — where the objects (the actual values) live.

Layout: heap in the CENTRE, frame on its left (arrows point right), operand
stack on its right (arrows point left) — so two arrows into the *same* object
arrive from opposite sides and never cross.

Payoffs: arrows move but objects don't; the work table is empty at the end of
the line; the PC points into code, not at any object.

Render (from the project root, inside the venv):
    manim -qh foundations/_manim/where_things_live.py WhereThingsLive
Output mp4 lands under media/videos/... — copy it to foundations/_media/.
"""

from manim import *

# --- Palette (matches operand_stack.py / the book's tutorial convention) ---
PC_COLOR = "#2196F3"      # blue   — program counter / current instruction
SLOT_COLOR = "#9C27B0"    # purple — frame slots (named lockers)
STACK_COLOR = "#4CAF50"   # green  — operand-stack plates (the work table)
HEAP_COLOR = "#FF9800"    # orange — heap objects (the actual values)
ARROW_COLOR = "#FFC107"   # amber  — a reference (an arrow to an object)
HIGHLIGHT = "#F44336"     # red    — emphasis / the money shot
DIM = "#607D8B"           # slate  — not-yet-run / done instructions


class WhereThingsLive(Scene):
    """Where variables, operands, objects, and the PC each live, for z = x + 5."""

    def construct(self) -> None:
        # ---------------------------------------------------------------
        # Title card
        # ---------------------------------------------------------------
        title = Text("Where do things live?", font_size=48)
        subtitle = Text(
            "one running line:  z = x + 5",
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
        source = Tex(r"\texttt{z = x + 5}", font_size=34)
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

        # The PC: a little triangle that points at the current instruction.
        pc = Triangle(color=PC_COLOR, fill_opacity=1).scale(0.11)
        pc.rotate(-PI / 2)  # point right
        pc.next_to(instructions[0], LEFT, buff=0.18)

        self.play(FadeIn(code_title), LaggedStartMap(FadeIn, instructions, lag_ratio=0.2))
        self.play(FadeIn(pc))

        def move_pc_to(idx: int) -> Animation:
            return pc.animate.next_to(instructions[idx], LEFT, buff=0.18)

        def light(idx: int) -> Animation:
            return instructions[idx].animate.set_color(PC_COLOR)

        def dim(idx: int) -> Animation:
            return instructions[idx].animate.set_color(DIM)

        # ===============================================================
        # REGION 4 — the heap (centre): objects live here
        # ===============================================================
        heap_title = Text("HEAP · objects", font_size=18, color=HEAP_COLOR)
        heap_box = RoundedRectangle(
            corner_radius=0.1, width=1.9, height=5.0,
            color=HEAP_COLOR, stroke_opacity=0.5,
        )
        heap_box.move_to(RIGHT * 0.6 + DOWN * 0.15)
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

        # obj 1 and obj 2 already exist (from earlier lines x = 1, y = 2).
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
        slot_z = make_slot("z", -0.85)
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
        base.move_to(RIGHT * 4.4 + DOWN * 1.9)
        stack_title.next_to(base, DOWN, buff=0.2)
        self.play(Create(base), FadeIn(stack_title))

        plate_h = 0.66

        def slot_center(level: int) -> np.ndarray:
            return base.get_center() + UP * (plate_h / 2 + level * plate_h)

        def make_plate(text: str, color) -> VGroup:
            rect = RoundedRectangle(
                corner_radius=0.06, width=1.5, height=plate_h,
                color=color, fill_color=color, fill_opacity=0.22,
            )
            lbl = Tex(text, font_size=24, color=WHITE)
            lbl.move_to(rect.get_center())
            return VGroup(rect, lbl)

        self.wait(0.5)

        # ---------------------------------------------------------------
        # STEP 1 — LOAD_FAST x : copy x's ARROW onto the table.
        #   slot x KEEPS its arrow -> obj1 now has TWO arrows. Money shot.
        # ---------------------------------------------------------------
        self.play(move_pc_to(0), light(0))
        plate1 = make_plate(r"\texttt{[ ]}", STACK_COLOR)
        plate1.move_to(slot_center(0)).shift(RIGHT * 2.0).set_opacity(0.0)
        self.play(plate1.animate.set_opacity(1.0).move_to(slot_center(0)), run_time=0.9)
        # the copied arrow: from the plate (on the right), pointing LEFT into obj1
        arr_s1 = ref_arrow(plate1, obj1, from_left=True)
        self.play(GrowArrow(arr_s1), run_time=0.9)

        # emphasise: one object, two arrows
        money = Text("one object —\ntwo arrows", font_size=22, color=HIGHLIGHT,
                     line_spacing=0.8)
        money.move_to([2.7, 1.9, 0])
        self.play(
            obj1[0].animate.set_stroke(HIGHLIGHT, width=6),
            arr_x.animate.set_color(HIGHLIGHT),
            arr_s1.animate.set_color(HIGHLIGHT),
            FadeIn(money),
            run_time=0.8,
        )
        self.wait(1.2)
        self.play(
            obj1[0].animate.set_stroke(HEAP_COLOR, width=4),
            arr_x.animate.set_color(ARROW_COLOR),
            arr_s1.animate.set_color(ARROW_COLOR),
            FadeOut(money),
            run_time=0.6,
        )
        self.wait(0.4)

        # ---------------------------------------------------------------
        # STEP 2 — LOAD_CONST 5 : object 5 appears, arrow from a new plate.
        # ---------------------------------------------------------------
        self.play(move_pc_to(1), light(1), dim(0))
        obj5 = make_object("5", -0.85)
        self.play(GrowFromCenter(obj5), run_time=0.7)
        plate2 = make_plate(r"\texttt{[ ]}", STACK_COLOR)
        plate2.move_to(slot_center(1)).shift(RIGHT * 2.0).set_opacity(0.0)
        self.play(plate2.animate.set_opacity(1.0).move_to(slot_center(1)), run_time=0.9)
        arr_s2 = ref_arrow(plate2, obj5, from_left=True)
        self.play(GrowArrow(arr_s2), run_time=0.9)
        self.wait(0.6)

        # ---------------------------------------------------------------
        # STEP 3 — BINARY_OP + : pop two plates, NEW object 6 on the heap.
        # ---------------------------------------------------------------
        self.play(move_pc_to(2), light(2), dim(1))
        self.play(
            plate1[0].animate.set_stroke(HIGHLIGHT, width=5),
            plate2[0].animate.set_stroke(HIGHLIGHT, width=5),
            run_time=0.5,
        )
        # the two plates and their arrows are consumed
        self.play(
            FadeOut(plate1, shift=RIGHT * 2.0), FadeOut(arr_s1),
            FadeOut(plate2, shift=RIGHT * 2.0), FadeOut(arr_s2),
            run_time=0.7,
        )
        # a brand-new object is born on the heap (objects don't move — new ones appear)
        obj6 = make_object("6", -1.85)
        self.play(GrowFromCenter(obj6), run_time=0.7)
        plate_r = make_plate(r"\texttt{[ ]}", STACK_COLOR)
        plate_r.move_to(slot_center(0))
        self.play(GrowFromCenter(plate_r), run_time=0.6)
        arr_sr = ref_arrow(plate_r, obj6, from_left=True)
        self.play(GrowArrow(arr_sr), run_time=0.9)
        self.wait(0.6)

        # ---------------------------------------------------------------
        # STEP 4 — STORE_FAST z : arrow lifts off the table into slot z.
        #   Work table empty again.
        # ---------------------------------------------------------------
        self.play(move_pc_to(3), light(3), dim(2))
        # slot z now points at obj6; the plate + its arrow leave the table
        arr_z = ref_arrow(slot_z, obj6)
        self.play(
            FadeOut(plate_r, shift=LEFT * 0.5),
            FadeOut(arr_sr),
            GrowArrow(arr_z),
            run_time=1.0,
        )
        # flash the now-empty table
        empty = Text("table empty again", font_size=20, color=STACK_COLOR)
        empty.next_to(base, UP, buff=0.35)
        self.play(FadeIn(empty))
        self.wait(1.0)
        self.play(FadeOut(empty))

        # ===============================================================
        # PAYOFF — the three takeaways
        # ===============================================================
        # 1) PC points into CODE, never at an object.
        code_ring = SurroundingRectangle(instructions, color=PC_COLOR, buff=0.15)
        pc_note = Text("PC points into CODE\nnever at an object",
                       font_size=20, color=PC_COLOR, line_spacing=0.8)
        pc_note.next_to(code_ring, DOWN, buff=0.3).align_to(code_ring, LEFT)
        self.play(Create(code_ring), FadeIn(pc_note))
        self.wait(1.6)
        self.play(FadeOut(code_ring), FadeOut(pc_note))

        # 2) arrows move, objects stay put.
        heap_ring = SurroundingRectangle(
            VGroup(obj1, obj2, obj5, obj6), color=HEAP_COLOR, buff=0.15,
        )
        heap_note = Text("objects never moved —\nonly arrows came and went",
                         font_size=20, color=HEAP_COLOR, line_spacing=0.8)
        heap_note.to_edge(DOWN, buff=0.3)
        self.play(Create(heap_ring), FadeIn(heap_note))
        self.wait(1.8)
        self.play(FadeOut(heap_ring), FadeOut(heap_note))

        # ---------------------------------------------------------------
        # Summary line
        # ---------------------------------------------------------------
        takeaway = Text(
            "names & operands hold arrows · objects live on the heap · PC points at code",
            font_size=22, color=ARROW_COLOR,
        )
        takeaway.to_edge(DOWN, buff=0.25)
        self.play(FadeOut(stack_title))
        self.play(Write(takeaway))
        self.wait(2.5)
