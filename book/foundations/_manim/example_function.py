"""The whole of example(), start to finish, across all four regions.

Third of a three-part pair (see where_things_live.py for the map, and
x_plus_5_steps.py for the push/pop zoom-in on `z = x + 5`). This one runs
the *entire* function from a blank slate:

    def example():
        x = 1
        y = 2
        z = x + 5

Every instruction moves the PC (fetch -> do -> advance, the interpreter
loop), and every LOAD/STORE moves an ARROW between the FRAME, the operand
STACK, and the HEAP — objects never move, only arrows do.

Render (from the project root, inside the venv):
    manim -qh foundations/_manim/example_function.py ExampleFunction
Output mp4 lands under media/videos/... — copy it to foundations/_media/.
"""

from manim import *

PC_COLOR = "#2196F3"
SLOT_COLOR = "#9C27B0"
STACK_COLOR = "#4CAF50"
HEAP_COLOR = "#FF9800"
ARROW_COLOR = "#FFC107"
HIGHLIGHT = "#F44336"
DIM = "#607D8B"


class ExampleFunction(Scene):
    """def example(): x = 1; y = 2; z = x + 5 — run end to end."""

    def construct(self) -> None:
        title = Text("Running example() end to end", font_size=44)
        subtitle = Text(
            "the interpreter loop, across all four regions",
            font_size=26, color=GREY,
        )
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1.4)
        self.play(FadeOut(title), FadeOut(subtitle))

        source = Tex(
            r"\texttt{def example():\ \ x=1\ \ y=2\ \ z=x+5}", font_size=26,
        )
        source.to_edge(UP, buff=0.3)
        self.play(Write(source))

        # ===============================================================
        # REGION 1 — bytecode + PC. Each step is fetch -> do -> advance.
        # ===============================================================
        code_title = Text("bytecode · CODE  (fetch → do → advance)", font_size=16, color=PC_COLOR)
        instr_texts = [
            r"\texttt{LOAD\_CONST 1}",
            r"\texttt{STORE\_FAST x}",
            r"\texttt{LOAD\_CONST 2}",
            r"\texttt{STORE\_FAST y}",
            r"\texttt{LOAD\_FAST  x}",
            r"\texttt{LOAD\_CONST 5}",
            r"\texttt{BINARY\_OP  +}",
            r"\texttt{STORE\_FAST z}",
        ]
        instructions = VGroup(*[Tex(t, font_size=18, color=DIM) for t in instr_texts])
        instructions.arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        instructions.to_edge(LEFT, buff=0.3).shift(UP * 0.1)
        code_title.next_to(instructions, UP, buff=0.3).align_to(instructions, LEFT)

        pc = Triangle(color=PC_COLOR, fill_opacity=1).scale(0.1)
        pc.rotate(-PI / 2)
        pc.next_to(instructions[0], LEFT, buff=0.15)

        self.play(FadeIn(code_title), LaggedStartMap(FadeIn, instructions, lag_ratio=0.08))
        self.play(FadeIn(pc))

        def move_pc(i):
            return pc.animate.next_to(instructions[i], LEFT, buff=0.15)

        def light(i):
            return instructions[i].animate.set_color(PC_COLOR)

        def dim(i):
            return instructions[i].animate.set_color(DIM)

        # ===============================================================
        # REGION 4 — heap (centre): objects appear here as they're made
        # ===============================================================
        heap_title = Text("HEAP · objects", font_size=16, color=HEAP_COLOR)
        heap_box = RoundedRectangle(
            corner_radius=0.1, width=1.8, height=5.0,
            color=HEAP_COLOR, stroke_opacity=0.5,
        )
        heap_box.move_to(RIGHT * 1.4 + DOWN * 0.15)
        heap_title.next_to(heap_box, UP, buff=0.15)
        self.play(Create(heap_box), FadeIn(heap_title))

        def make_object(value: str, y: float) -> VGroup:
            circ = RoundedRectangle(
                corner_radius=0.32, width=0.9, height=0.65,
                color=HEAP_COLOR, fill_color=HEAP_COLOR, fill_opacity=0.3,
            )
            lbl = Tex(rf"\texttt{{{value}}}", font_size=26, color=WHITE)
            lbl.move_to(circ.get_center())
            grp = VGroup(circ, lbl)
            grp.move_to([heap_box.get_center()[0], y, 0])
            return grp

        # ===============================================================
        # REGION 2 — frame (left of heap): named slots, initially empty
        # ===============================================================
        frame_title = Text("FRAME · locals", font_size=16, color=SLOT_COLOR)
        frame_box = RoundedRectangle(
            corner_radius=0.1, width=1.7, height=3.4,
            color=SLOT_COLOR, stroke_opacity=0.5,
        )
        frame_box.move_to(LEFT * 2.7 + DOWN * 0.05)
        frame_title.next_to(frame_box, UP, buff=0.15)

        def make_slot(name: str, y: float) -> VGroup:
            rect = RoundedRectangle(
                corner_radius=0.06, width=1.0, height=0.6,
                color=SLOT_COLOR, fill_color=SLOT_COLOR, fill_opacity=0.15,
            )
            rect.move_to([frame_box.get_center()[0] + 0.15, y, 0])
            tag = Tex(rf"\texttt{{{name}}}", font_size=24, color=SLOT_COLOR)
            tag.next_to(rect, LEFT, buff=0.12)
            return VGroup(rect, tag)

        slot_x = make_slot("x", 1.35)
        slot_y = make_slot("y", 0.25)
        slot_z = make_slot("z", -0.85)
        slots = VGroup(slot_x, slot_y, slot_z)
        self.play(Create(frame_box), FadeIn(frame_title))
        self.play(LaggedStartMap(FadeIn, slots, lag_ratio=0.2))

        def ref_arrow(src, dst, from_left: bool = False) -> Arrow:
            start = src[0].get_left() if from_left else src[0].get_right()
            end = dst[0].get_right() if from_left else dst[0].get_left()
            return Arrow(
                start, end, color=ARROW_COLOR, buff=0.08,
                stroke_width=4, max_tip_length_to_length_ratio=0.18,
            )

        # ===============================================================
        # REGION 3 — operand stack (right of heap): empty work table
        # ===============================================================
        stack_title = Text("operand stack · work table", font_size=16, color=STACK_COLOR)
        base = Line(LEFT * 0.8, RIGHT * 0.8, color=GREY)
        base.move_to(RIGHT * 5.6 + DOWN * 1.9)
        stack_title.next_to(base, DOWN, buff=0.2)
        self.play(Create(base), FadeIn(stack_title))

        plate_h = 0.6

        def slot_center(level: int) -> np.ndarray:
            return base.get_center() + UP * (plate_h / 2 + level * plate_h)

        def make_plate(text: str, color=STACK_COLOR) -> VGroup:
            rect = RoundedRectangle(
                corner_radius=0.06, width=1.4, height=plate_h,
                color=color, fill_color=color, fill_opacity=0.22,
            )
            lbl = Tex(text, font_size=22, color=WHITE)
            lbl.move_to(rect.get_center())
            return VGroup(rect, lbl)

        self.wait(0.3)

        # ---------------------------------------------------------------
        # x = 1 :  LOAD_CONST 1 (push), STORE_FAST x (pop -> slot x)
        # ---------------------------------------------------------------
        self.play(move_pc(0), light(0))
        obj1 = make_object("1", 1.35)
        self.play(GrowFromCenter(obj1), run_time=0.5)
        p = make_plate(r"\texttt{[ ]}")
        p.move_to(slot_center(0)).shift(RIGHT * 2.0).set_opacity(0.0)
        self.play(p.animate.set_opacity(1.0).move_to(slot_center(0)), run_time=0.6)
        arr = ref_arrow(p, obj1, from_left=True)
        self.play(GrowArrow(arr), run_time=0.6)

        self.play(move_pc(1), light(1), dim(0))
        arr_x = ref_arrow(slot_x, obj1)
        self.play(FadeOut(p), FadeOut(arr), GrowArrow(arr_x), run_time=0.7)
        self.wait(0.3)

        # ---------------------------------------------------------------
        # y = 2 :  LOAD_CONST 2 (push), STORE_FAST y (pop -> slot y)
        # ---------------------------------------------------------------
        self.play(move_pc(2), light(2), dim(1))
        obj2 = make_object("2", 0.25)
        self.play(GrowFromCenter(obj2), run_time=0.5)
        p = make_plate(r"\texttt{[ ]}")
        p.move_to(slot_center(0)).shift(RIGHT * 2.0).set_opacity(0.0)
        self.play(p.animate.set_opacity(1.0).move_to(slot_center(0)), run_time=0.6)
        arr = ref_arrow(p, obj2, from_left=True)
        self.play(GrowArrow(arr), run_time=0.6)

        self.play(move_pc(3), light(3), dim(2))
        arr_y = ref_arrow(slot_y, obj2)
        self.play(FadeOut(p), FadeOut(arr), GrowArrow(arr_y), run_time=0.7)
        self.wait(0.3)

        # ---------------------------------------------------------------
        # z = x + 5
        # ---------------------------------------------------------------
        # LOAD_FAST x -> copy x's arrow onto the table (slot x keeps it)
        self.play(move_pc(4), light(4), dim(3))
        p1 = make_plate(r"\texttt{[ ]}")
        p1.move_to(slot_center(0)).shift(RIGHT * 2.0).set_opacity(0.0)
        self.play(p1.animate.set_opacity(1.0).move_to(slot_center(0)), run_time=0.6)
        arr_s1 = ref_arrow(p1, obj1, from_left=True)
        self.play(GrowArrow(arr_s1), run_time=0.6)

        money = Text("one object — two arrows", font_size=18, color=HIGHLIGHT)
        money.move_to([3.4, 1.9, 0])
        self.play(
            obj1[0].animate.set_stroke(HIGHLIGHT, width=5),
            arr_x.animate.set_color(HIGHLIGHT),
            arr_s1.animate.set_color(HIGHLIGHT),
            FadeIn(money),
            run_time=0.6,
        )
        self.wait(0.9)
        self.play(
            obj1[0].animate.set_stroke(HEAP_COLOR, width=4),
            arr_x.animate.set_color(ARROW_COLOR),
            arr_s1.animate.set_color(ARROW_COLOR),
            FadeOut(money),
            run_time=0.5,
        )

        # LOAD_CONST 5 -> new object 5, push its arrow
        self.play(move_pc(5), light(5), dim(4))
        obj5 = make_object("5", -0.85)
        self.play(GrowFromCenter(obj5), run_time=0.5)
        p2 = make_plate(r"\texttt{[ ]}")
        p2.move_to(slot_center(1)).shift(RIGHT * 2.0).set_opacity(0.0)
        self.play(p2.animate.set_opacity(1.0).move_to(slot_center(1)), run_time=0.6)
        arr_s2 = ref_arrow(p2, obj5, from_left=True)
        self.play(GrowArrow(arr_s2), run_time=0.6)
        self.wait(0.3)

        # BINARY_OP + -> pop two, new object 6 born, push its arrow
        self.play(move_pc(6), light(6), dim(5))
        self.play(
            p1[0].animate.set_stroke(HIGHLIGHT, width=4),
            p2[0].animate.set_stroke(HIGHLIGHT, width=4),
            run_time=0.4,
        )
        self.play(
            FadeOut(p1, shift=RIGHT * 2.0), FadeOut(arr_s1),
            FadeOut(p2, shift=RIGHT * 2.0), FadeOut(arr_s2),
            run_time=0.6,
        )
        obj6 = make_object("6", -1.85)
        self.play(GrowFromCenter(obj6), run_time=0.5)
        pr = make_plate(r"\texttt{[ ]}")
        pr.move_to(slot_center(0))
        self.play(GrowFromCenter(pr), run_time=0.5)
        arr_sr = ref_arrow(pr, obj6, from_left=True)
        self.play(GrowArrow(arr_sr), run_time=0.6)
        self.wait(0.3)

        # STORE_FAST z -> pop into slot z
        self.play(move_pc(7), light(7), dim(6))
        arr_z = ref_arrow(slot_z, obj6)
        self.play(FadeOut(pr), FadeOut(arr_sr), GrowArrow(arr_z), run_time=0.8)
        self.play(dim(7))

        empty = Text("stack empty again", font_size=18, color=STACK_COLOR)
        empty.next_to(base, UP, buff=0.3)
        self.play(FadeIn(empty))
        self.wait(0.9)
        self.play(FadeOut(empty))

        # ===============================================================
        # PAYOFF
        # ===============================================================
        heap_ring = SurroundingRectangle(VGroup(obj1, obj2, obj5, obj6), color=HEAP_COLOR, buff=0.12)
        heap_note = Text("objects never moved — only arrows came and went", font_size=18, color=HEAP_COLOR)
        heap_note.to_edge(DOWN, buff=0.3)
        self.play(Create(heap_ring), FadeIn(heap_note))
        self.wait(1.6)
        self.play(FadeOut(heap_ring), FadeOut(heap_note))

        takeaway = Text(
            "fetch → do → advance · names & operands hold arrows · objects live on the heap",
            font_size=22, color=ARROW_COLOR,
        )
        takeaway.to_edge(DOWN, buff=0.25)
        self.play(FadeOut(stack_title))
        self.play(Write(takeaway))
        self.wait(2.4)
