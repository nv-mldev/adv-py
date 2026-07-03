"""Operand-stack animation for `a + b`.

Renders the CPython "loop with a small stack" idea from
foundations/01_how_python_runs.qmd: bytecode instructions run on the left
while boxes push onto / pop off an operand stack (a pile of plates) on the
right, in sync.

Render (from the project root, inside the venv):
    manim -qh foundations/_manim/operand_stack.py OperandStack
Output mp4 lands under media/videos/... and is copied to foundations/_media/.
"""

from manim import *

# --- Palette (matches the book's tutorial color convention) ---
INSTR_COLOR = "#2196F3"   # blue  — bytecode instruction being run
PLATE_A = "#4CAF50"       # green — value a
PLATE_B = "#FF9800"       # orange — value b
RESULT_COLOR = "#FFC107"  # amber — the derived result
DIM = "#607D8B"           # slate — not-yet-run / done instructions
HIGHLIGHT = "#F44336"     # red   — the pop emphasis


class OperandStack(Scene):
    """How `a + b` runs: push a, push b, pop-two-add, push result."""

    def construct(self) -> None:
        # ---------------------------------------------------------------
        # Title card
        # ---------------------------------------------------------------
        title = Text("The operand stack", font_size=48)
        subtitle = Text(
            "how the interpreter runs  a + b",
            font_size=26,
            color=GREY,
        )
        subtitle.next_to(title, DOWN, buff=0.3)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ---------------------------------------------------------------
        # Layout: source line (top), instructions (left), stack (right)
        # ---------------------------------------------------------------
        source = Tex(r"\texttt{def add(a, b):\ \ total = a + b}", font_size=30)
        source.to_edge(UP, buff=0.6)
        self.play(Write(source))

        # The four bytecode steps, listed on the left.
        instr_texts = [
            r"\texttt{LOAD\_FAST  a}",
            r"\texttt{LOAD\_FAST  b}",
            r"\texttt{BINARY\_OP  +}",
            r"\texttt{(result)}",
        ]
        instructions = VGroup(
            *[Tex(t, font_size=30, color=DIM) for t in instr_texts]
        )
        instructions.arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        instructions.to_edge(LEFT, buff=0.9).shift(DOWN * 0.4)
        self.play(LaggedStartMap(FadeIn, instructions, lag_ratio=0.2))

        # A little arrow that points at the current instruction.
        cursor = Triangle(color=INSTR_COLOR, fill_opacity=1).scale(0.12)
        cursor.rotate(-PI / 2)  # point right
        cursor.next_to(instructions[0], LEFT, buff=0.25)
        self.play(FadeIn(cursor))
        self.wait(0.5)

        # ---------------------------------------------------------------
        # The stack: a base line on the right, boxes grow upward.
        # ---------------------------------------------------------------
        stack_label = Text("operand stack", font_size=22, color=GREY)
        base = Line(LEFT * 1.1, RIGHT * 1.1, color=GREY)
        base.shift(RIGHT * 3.3 + DOWN * 2.6)
        stack_label.next_to(base, DOWN, buff=0.2)
        self.play(Create(base), FadeIn(stack_label))

        box_w, box_h = 2.0, 0.75
        # y-center of the slot at a given height (0 = bottom slot).
        def slot_center(level: int) -> np.ndarray:
            return base.get_center() + UP * (box_h / 2 + level * box_h)

        def make_plate(text: str, color) -> VGroup:
            rect = RoundedRectangle(
                corner_radius=0.08,
                width=box_w,
                height=box_h,
                color=color,
                fill_color=color,
                fill_opacity=0.25,
            )
            lbl = Tex(text, font_size=30, color=WHITE)
            lbl.move_to(rect.get_center())
            return VGroup(rect, lbl)

        def move_cursor_to(idx: int) -> Animation:
            return cursor.animate.next_to(instructions[idx], LEFT, buff=0.25)

        def light(idx: int) -> Animation:
            return instructions[idx].animate.set_color(INSTR_COLOR)

        def dim(idx: int) -> Animation:
            return instructions[idx].animate.set_color(DIM)

        # ---------------------------------------------------------------
        # Step 1 — LOAD_FAST a  → push a=1
        # ---------------------------------------------------------------
        plate_a = make_plate(r"\texttt{a}", PLATE_A)
        plate_a.move_to(slot_center(0)).shift(RIGHT * 3.5)  # start off-stack
        plate_a.set_opacity(0.0)
        self.play(move_cursor_to(0), light(0))
        self.play(
            plate_a.animate.set_opacity(1.0).move_to(slot_center(0)),
            run_time=1.0,
        )
        self.wait(0.7)

        # ---------------------------------------------------------------
        # Step 2 — LOAD_FAST b  → push b=2 on top
        # ---------------------------------------------------------------
        plate_b = make_plate(r"\texttt{b}", PLATE_B)
        plate_b.move_to(slot_center(1)).shift(RIGHT * 3.5)
        plate_b.set_opacity(0.0)
        self.play(move_cursor_to(1), light(1), dim(0))
        self.play(
            plate_b.animate.set_opacity(1.0).move_to(slot_center(1)),
            run_time=1.0,
        )
        self.wait(0.7)

        # ---------------------------------------------------------------
        # Step 3 — BINARY_OP +  → pop b, pop a, push a+b
        # ---------------------------------------------------------------
        self.play(move_cursor_to(2), light(2), dim(1))
        # flash the two plates being consumed
        self.play(
            plate_a[0].animate.set_stroke(HIGHLIGHT, width=5),
            plate_b[0].animate.set_stroke(HIGHLIGHT, width=5),
            run_time=0.6,
        )
        # pop both off the top, then collapse into the result
        plate_result = make_plate(r"\texttt{a + b}", RESULT_COLOR)
        plate_result.move_to(slot_center(0))
        self.play(
            FadeOut(plate_a, shift=RIGHT * 3.5),
            FadeOut(plate_b, shift=RIGHT * 3.5),
            run_time=0.8,
        )
        self.play(GrowFromCenter(plate_result), run_time=0.8)
        self.wait(0.7)

        # ---------------------------------------------------------------
        # Step 4 — result sits on the stack
        # ---------------------------------------------------------------
        self.play(move_cursor_to(3), light(3), dim(2))
        self.play(
            plate_result[0].animate.set_stroke(RESULT_COLOR, width=5),
            rate_func=there_and_back,
            run_time=0.8,
        )
        self.wait(1.0)

        # ---------------------------------------------------------------
        # Summary line
        # ---------------------------------------------------------------
        takeaway = Text(
            "push a, push b, pop-two-and-add, push result",
            font_size=26,
            color=RESULT_COLOR,
        )
        takeaway.to_edge(DOWN, buff=0.25)
        self.play(FadeOut(stack_label))
        self.play(Write(takeaway))
        self.wait(2.0)
