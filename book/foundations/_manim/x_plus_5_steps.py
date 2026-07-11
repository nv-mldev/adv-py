"""x + 5, instruction by instruction: each one maps to a push or a pop.

Second of a three-part pair (see where_things_live.py for the map, and
example_function.py for the full run). This one zooms into just the
`z = x + 5` part of example() and shows, one instruction at a time, that
each bytecode op is either a PUSH onto the operand stack or a POP off it:

    LOAD_FAST  x     -> push (x's value goes on top)
    LOAD_CONST 5     -> push (5 goes on top)
    BINARY_OP  +     -> pop, pop, push (the result)
    STORE_FAST z     -> pop (into slot z)

Render (from the project root, inside the venv):
    manim -qh foundations/_manim/x_plus_5_steps.py XPlus5Steps
Output mp4 lands under media/videos/... — copy it to foundations/_media/.
"""

from manim import *

PC_COLOR = "#2196F3"
STACK_COLOR = "#4CAF50"
RESULT_COLOR = "#FFC107"
DIM = "#607D8B"
HIGHLIGHT = "#F44336"


class XPlus5Steps(Scene):
    """Every instruction in `z = x + 5` is a push or a pop."""

    def construct(self) -> None:
        title = Text("Each instruction: a push, or a pop", font_size=44)
        subtitle = Text("z = x + 5, one step at a time", font_size=26, color=GREY)
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1.4)
        self.play(FadeOut(title), FadeOut(subtitle))

        source = Tex(r"\texttt{z = x + 5}", font_size=32)
        source.to_edge(UP, buff=0.4)
        self.play(Write(source))

        instr_texts = [
            r"\texttt{LOAD\_FAST  x}",
            r"\texttt{LOAD\_CONST 5}",
            r"\texttt{BINARY\_OP  +}",
            r"\texttt{STORE\_FAST z}",
        ]
        tags = ["push", "push", "pop · pop · push", "pop"]
        instructions = VGroup(*[Tex(t, font_size=26, color=DIM) for t in instr_texts])
        instructions.arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        instructions.to_edge(LEFT, buff=0.9).shift(DOWN * 0.2)

        tag_labels = VGroup()
        for instr, tag in zip(instructions, tags):
            lbl = Text(tag, font_size=20, color=STACK_COLOR)
            lbl.next_to(instr, RIGHT, buff=0.6)
            tag_labels.add(lbl)

        pc = Triangle(color=PC_COLOR, fill_opacity=1).scale(0.12)
        pc.rotate(-PI / 2)
        pc.next_to(instructions[0], LEFT, buff=0.2)

        self.play(LaggedStartMap(FadeIn, instructions, lag_ratio=0.2))
        self.play(FadeIn(pc))

        base = Line(LEFT * 1.1, RIGHT * 1.1, color=GREY)
        base.shift(RIGHT * 3.5 + DOWN * 2.2)
        stack_label = Text("operand stack", font_size=20, color=GREY)
        stack_label.next_to(base, DOWN, buff=0.2)
        self.play(Create(base), FadeIn(stack_label))

        plate_h = 0.72

        def slot_center(level: int) -> np.ndarray:
            return base.get_center() + UP * (plate_h / 2 + level * plate_h)

        def make_plate(text: str, color=STACK_COLOR) -> VGroup:
            rect = RoundedRectangle(
                corner_radius=0.08, width=1.8, height=plate_h,
                color=color, fill_color=color, fill_opacity=0.25,
            )
            lbl = Tex(text, font_size=28, color=WHITE)
            lbl.move_to(rect.get_center())
            return VGroup(rect, lbl)

        def move_pc(i):
            return pc.animate.next_to(instructions[i], LEFT, buff=0.2)

        def light(i):
            return instructions[i].animate.set_color(PC_COLOR)

        def dim(i):
            return instructions[i].animate.set_color(DIM)

        # STEP 1 — LOAD_FAST x -> push
        self.play(move_pc(0), light(0))
        self.play(FadeIn(tag_labels[0]))
        p1 = make_plate(r"\texttt{x}\ (1)")
        p1.move_to(slot_center(0)).shift(RIGHT * 2.5).set_opacity(0.0)
        self.play(p1.animate.set_opacity(1.0).move_to(slot_center(0)), run_time=0.8)
        self.wait(0.5)
        self.play(FadeOut(tag_labels[0]))

        # STEP 2 — LOAD_CONST 5 -> push
        self.play(move_pc(1), light(1), dim(0))
        self.play(FadeIn(tag_labels[1]))
        p2 = make_plate(r"\texttt{5}")
        p2.move_to(slot_center(1)).shift(RIGHT * 2.5).set_opacity(0.0)
        self.play(p2.animate.set_opacity(1.0).move_to(slot_center(1)), run_time=0.8)
        self.wait(0.5)
        self.play(FadeOut(tag_labels[1]))

        # STEP 3 — BINARY_OP + -> pop, pop, push
        self.play(move_pc(2), light(2), dim(1))
        self.play(FadeIn(tag_labels[2]))
        self.play(
            p1[0].animate.set_stroke(HIGHLIGHT, width=5),
            p2[0].animate.set_stroke(HIGHLIGHT, width=5),
            run_time=0.5,
        )
        self.play(FadeOut(p1, shift=RIGHT * 2.5), FadeOut(p2, shift=RIGHT * 2.5), run_time=0.7)
        p3 = make_plate(r"\texttt{6}", RESULT_COLOR)
        p3.move_to(slot_center(0))
        self.play(GrowFromCenter(p3), run_time=0.7)
        self.wait(0.5)
        self.play(FadeOut(tag_labels[2]))

        # STEP 4 — STORE_FAST z -> pop
        self.play(move_pc(3), light(3), dim(2))
        self.play(FadeIn(tag_labels[3]))
        self.play(FadeOut(p3, shift=LEFT * 3.0), run_time=0.8)
        empty = Text("stack empty again", font_size=20, color=STACK_COLOR)
        empty.next_to(base, UP, buff=0.3)
        self.play(FadeIn(empty))
        self.wait(1.0)

        takeaway = Text(
            "every instruction is just a push or a pop on the operand stack",
            font_size=24, color=STACK_COLOR,
        )
        takeaway.to_edge(DOWN, buff=0.3)
        self.play(FadeOut(empty), FadeOut(tag_labels[3]))
        self.play(Write(takeaway))
        self.wait(2.3)
