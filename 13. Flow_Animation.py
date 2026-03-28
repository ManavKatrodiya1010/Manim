from manim import *

class Flow1(Scene):
    def construct(self):
        circle = Circle()
        square = Square()
        triangle = Triangle()

        self.play(
            Succession(
                Create(circle),
                Transform(circle, square),
                Transform(circle, triangle),
                FadeOut(circle)
            )
        )
        self.wait(0.5)

class Flow2(Scene):
    def construct(self):
        shapes = VGroup(
            Circle(), 
            Square(), 
            Triangle()
        ).arrange(RIGHT, buff = 1)

        self.play(
            LaggedStart(
                *[Create(shape) for shape in shapes],
                lag_ratio = 0.5
            )
        )
        self.wait(0.5)

        self.play(
            Succession(
                shapes[0].animate.shift(UP),
                shapes[1].animate.shift(UP),
                shapes[2].animate.shift(UP),
            )
        )
        self.wait(0.5)

from manim import *

class FlowMaster(Scene):
    def construct(self):
        circles = VGroup(
            *[Circle(color=WHITE) for _ in range(5)]
        ).arrange(RIGHT, buff=0.5)

        self.play(
            LaggedStart(
                *[Create(circle) for circle in circles],
                lag_ratio = 0.5
            )
        )
        self.wait(0.5)

        self.play(
            Succession(
                *[circles[i].animate.set_color(RED) for i in range(5)]
            )
        )
        self.wait(0.5)

        self.play(
            FadeOut(circles)
        )
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        shapes = VGroup(
            *[Square() for _ in range(6)]
        ).arrange_in_grid(rows = 2, cols= 3, buff = 1)

        self.play(
            LaggedStart(
                *[
                    Succession(
                        Create(shape),
                        Rotate(shape, angle = PI),
                    )
                    for shape in shapes
                ],
                lag_ratio = 0.5
            )
        )
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        circle = Circle()

        self.play(
            Succession(
                
                # Step 1: Create circle
                Create(circle),
                # Step 2: Transform to square
                Transform(circle, Square()),
                # Step 3: Transform to triangle
                Transform(circle, Triangle()),
                # Step 4: Transform to star
                Transform(circle, Star()),
                # Step 5: Transform back to circle
                Transform(circle, Circle()),
            )
        )
        self.wait(0.5)

class Task3(Scene):
    def construct(self):
        shapes = VGroup(
            Circle(color=WHITE),
            Square(color=WHITE),
            Triangle(color=WHITE),
            Star(color=WHITE)
        ).arrange(RIGHT, buff=1)
        self.play(
            LaggedStart(
                *[Create(shape) for shape in shapes],
                lag_ratio=0.5
            )
        )
        self.wait(0.5)

        self.play(
            Succession(
                *[shape.animate.shift(UP) for shape in shapes],
            )
        )
        self.wait(0.5)

        self.play(
            AnimationGroup(
                *[shape.animate.set_color(RED) for shape in shapes],
            )
        )
        self.wait(0.5)

        self.play(
            LaggedStart(
                *[FadeOut(shapes[i]) for i in range(3, -1, -1)],
                lag_ratio=0.5
            )
        )
        self.wait(0.5)

class Task4(Scene):
    def construct(self):
        dot = Dot()
        step = [linear, smooth, rush_into, there_and_back]

        for i in step:
            self.play(Create(dot))
            self.wait(0.5)

            self.play(
                dot.animate.move_to(RIGHT*2),
                rate_func = i,
                run_time = 2
            )
            self.wait(0.5)

            self.play(FadeOut(dot))
            self.wait(0.5)

            dot.move_to(ORIGIN)

class BonusTask(Scene):
    def construct(self):
        title = Text("Hello Manim")
        shapes = VGroup(
            Circle(color=WHITE),
            Square(color=WHITE),
            Triangle(color=WHITE)
        ).arrange(RIGHT, buff=1).next_to(title, DOWN)

        self.play(
            LaggedStart(
                *[Write(char) for char in title],
                lag_ratio=0.5
            )
        )
        self.wait(0.5)

        self.play(title.animate.move_to(UP*2))
        self.wait(0.5)

        self.play(
            LaggedStart(
                *[Create(shape) for shape in shapes],
                lag_ratio=0.5
            )
        )
        self.wait(0.5)

        self.play(
            Succession(
                *[shape.animate(rate_func = there_and_back).scale(1.5) for shape in shapes], 
                run_time = 3
            )
        )
        self.wait(0.5)

        self.play(FadeOut(shapes), FadeOut(title))
        self.wait(0.5)