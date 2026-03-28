from manim import *
import numpy as np

class BasicUpdater(Scene):
    def construct(self):
        dot = Dot()
        self.add(dot)

        dot.add_updater(lambda x: x.shift(RIGHT * 0.02))
        self.wait(2)
        dot.clear_updaters()

class BasicValueTracker(Scene):
    def construct(self):
        tracker = ValueTracker(0)

        dot = Dot()
        dot.add_updater(lambda x: x.move_to(RIGHT * tracker.get_value()))

        self.add(dot)
        self.play(tracker.animate.set_value(4), run_time=3)
        self.wait(0.5)

class BasicValueTracker2(Scene):
    def construct(self):
        tracker = ValueTracker(0)
        dot = Dot()

        dot.add_updater(lambda x: x.move_to(RIGHT * tracker.get_value()))

        line = always_redraw(
            lambda: Line(ORIGIN, dot.get_center())
        )
        self.add(dot)
        self.play(tracker.animate.set_value(4), run_time=3)
        self.wait(0.5)

class UpdaterValueTracker(Scene):
    def construct(self):
        tracker = ValueTracker(0)
        dot = Dot()

        dot.add_updater(
            lambda x: x.move_to(RIGHT * tracker.get_value())
        )

        number = always_redraw(
            lambda: DecimalNumber(
                tracker.get_value(),
                num_decimal_places=2,
            ).next_to(dot, UP)
        )

        self.add(dot, number)
        self.play(tracker.animate.set_value(5), run_time=3)
        self.wait(0.5)

class Test(Scene):
    def construct(self):
        tex = MathTex("x^2 + y^2 = z^2")
        self.play(Write(tex))
        self.wait()

class Task1(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            axis_config={"include_numbers": True},
        )
        self.play(Create(axes))
        self.wait(0.5)

        graph = axes.plot(lambda x: x**2 / 4, color=BLUE)
        self.play(Create(graph))
        self.wait(0.5)

        tracker = ValueTracker(-3)

        dot = Dot(color=RED)

        dot.add_updater(
            lambda x:x.move_to(
                axes.c2p(
                    tracker.get_value(),
                    tracker.get_value()**2 / 4,
                )
            )
        )

        self.add(axes, graph, dot)
        self.play(tracker.animate.set_value(3), run_time=4)
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        axes = Axes(
            x_range = [-4, 4, 1],
            y_range = [-4, 4, 1],
            axis_config = {"include_numbers" : True}
        )
        self.play(Create(axes))
        self.wait(0.5)
        
        graph = axes.plot(lambda x: x**2 / 4, color = BLUE)
        self.play(Create(graph))
        self.wait(0.5)
        
        tracker = ValueTracker(-3)
        
        dot = always_redraw(
            lambda: Dot(
                axes.c2p(
                    tracker.get_value(),
                    tracker.get_value()**2 / 4
                ),
                color = RED
            )
        )
        self.play(Create(dot))
        self.wait(0.5)
        
        tangent = always_redraw(
            lambda: axes.get_secant_slope_group(
                x=tracker.get_value(),
                graph=graph,
                dx=0.001,
                secant_line_color=YELLOW,
                secant_line_length=4,
            )
        )
        self.play(Create(tangent))
        self.wait(0.5)
        
        self.play(tracker.animate.set_value(3), run_time=5)
        self.wait(0.5)

class Task3(Scene):
    def construct(self):
        axes = Axes(
            x_range = [-4, 4, 1],
            y_range = [-4, 4, 1],
            axis_config = {"include_numbers" : True}
        )
        self.play(Create(axes))
        self.wait(0.5)
        
        graph = axes.plot(lambda x: np.sin(x), color = BLUE)
        self.play(Create(graph))
        self.wait(0.5)
        
        tracker = ValueTracker(-3)
        
        dot = always_redraw(
            lambda: Dot(
                axes.c2p(
                    tracker.get_value(),
                    np.sin(tracker.get_value()),
                ),
                color = RED
            )
        )
        
        v_line = always_redraw(
            lambda: Line(
                axes.c2p(tracker.get_value(), 0),  # bottom point (x, 0)
                axes.c2p(
                    tracker.get_value(),
                    np.sin(tracker.get_value())
                ),  # top point (x, sin(x))
                color=YELLOW
            )
        )
        
        h_line = always_redraw(
            lambda: Line(
                axes.c2p(0, np.sin(tracker.get_value())),  # left point (0, sin(x))
                axes.c2p(
                    tracker.get_value(),
                    np.sin(tracker.get_value())
                ),  # right point (x, sin(x))
                color=GREEN
            )
        )
        
        number = DecimalNumber(
            0,
            num_decimal_places=2,
            color=WHITE
        )
        
        number.add_updater(
            lambda x: x.set_value(
                np.sin(tracker.get_value())
            ).next_to(dot, UP)
        )
        
        self.add(dot, v_line, h_line, number)
        
        self.play(tracker.animate.set_value(3), run_time=5)
        self.wait(0.5)

class Task4(Scene):
    def construct(self):
        axes = Axes(
            x_range = [-4, 4, 1],
            y_range = [-4, 4, 1],
            axis_config = {"include_numbers" : True}
        )
        self.play(Create(axes))
        self.wait(0.5)
        
        graph = axes.plot(lambda x: np.cos(x), color = BLUE)
        self.play(Create(graph))
        self.wait(0.5)
        
        tracker = ValueTracker(-3)
        
        dot = always_redraw(
            lambda: Dot(
                axes.c2p(
                    tracker.get_value(),
                    np.cos(tracker.get_value()),
                ),
                color = RED
            )
        )
        
        v_line = always_redraw(
            lambda: Line(
                axes.c2p(tracker.get_value(), 0),  # bottom point (x, 0)
                axes.c2p(
                    tracker.get_value(),
                    np.cos(tracker.get_value())
                ),  # top point (x, sin(x))
                color=YELLOW
            )
        )
        
        h_line = always_redraw(
            lambda: Line(
                axes.c2p(0, np.sin(tracker.get_value())),  # left point (0, sin(x))
                axes.c2p(
                    tracker.get_value(),
                    np.cos(tracker.get_value())
                ),  # right point (x, sin(x))
                color=GREEN
            )
        )
        
        number = DecimalNumber(
            0,
            num_decimal_places=2,
            color=WHITE
        )
        
        number.add_updater(
            lambda x: x.set_value(
                np.cos(tracker.get_value())
            ).next_to(dot, UP)
        )
        
        self.add(dot, v_line, h_line, number)
        
        self.play(tracker.animate.set_value(3), run_time=5)
        self.wait(0.5)