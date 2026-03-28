from manim import *
import numpy as np

class Graph(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-5, 5, 1],
            axis_config={"include_numbers" : True}
        )
        
        labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
        
        graph  = axes.plot(lambda x: x**2, color = BLUE)
        
        self.play(Create(axes))
        self.wait(0.5)
        
        self.play(Write(labels))
        self.wait(0.5)
        
        self.play(Create(graph))
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-5, 5, 1],
            axis_config={"include_numbers" : True}
        )
        
        labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
        
        graph = axes.plot(
            lambda x: np.sin(x), 
            x_range=[-6,6],
            color = BLUE,
        )
        
        self.play(Create(axes))
        self.wait(0.5)
        
        self.play(Write(labels))
        self.wait(0.5)
        
        self.play(Create(graph))
        self.wait(0.5)

class DerivativeIntro(Scene):
    def construct(self):
        
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-1, 10, 1],
            axis_config={"include_numbers": True}
        )
        
        graph = axes.plot(lambda x: x**2, color = BLUE, x_range=[-3,3])
        
        tracker = ValueTracker(-2)
        
        dot = always_redraw(
            lambda: Dot(
                axes.c2p(
                    tracker.get_value(),
                    tracker.get_value()**2
                ),
                color=RED
            )
        )
        
        tangent = always_redraw(
            lambda: axes.get_secant_slope_group(
                x = tracker.get_value(),
                graph=graph,
                dx = 0.001,
                secant_line_color=YELLOW,
                secant_line_length=4,       
            )
        )
        
        slope_value = always_redraw(
            lambda: DecimalNumber(
                2 * tracker.get_value(),
                num_decimal_places=2,
                color=WHITE
            ).next_to(dot, UP)
        )
        
        self.play(Create(axes))
        self.wait(0.5)
        
        self.play(Create(graph))
        self.wait(0.5)
        
        self.play(Create(dot))
        self.wait(0.5)
        
        self.play(Create(tangent))
        self.wait(0.5)
        
        self.add(slope_value)
        
        self.play(tracker.animate.set_value(2), run_time=5)
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            axis_config={"include_numbers": True}
        )
        
        self.play(Create(axes))
        self.wait(0.5)
        
        graph = axes.plot(lambda x: np.sin(x), color = BLUE)
        
        self.play(Create(graph))
        self.wait(0.5)
        
        tracker = ValueTracker(-3)
        
        dot  = always_redraw(
            lambda: Dot(
                axes.c2p(
                    tracker.get_value(),
                    np.sin(tracker.get_value())
                ),
                color=RED
            )
        )
        
        self.play(Create(dot))
        self.wait(0.5)
        
        tangent = always_redraw(
            lambda: axes.get_secant_slope_group(
                x = tracker.get_value(),
                graph = graph,
                dx = 0.001,
                secant_line_color = YELLOW,
                secant_line_length = 3
            )
        )
        
        self.play(Create(tangent))
        self.wait(0.5)
        
        slope_value = always_redraw(
            lambda: DecimalNumber(
                np.cos(tracker.get_value()),
                num_decimal_places=2,
                color=WHITE
            ).next_to(dot, UP)
        )
        
        self.add(slope_value)
        
        self.play(tracker.animate.set_value(3), run_time=5)
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            axis_config={"include_numbers": True}
        )
        
        self.play(Create(axes))
        self.wait(0.5)
        
        graph1 = axes.plot(lambda x: np.sin(x), color = BLUE)
        graph2 = axes.plot(lambda x: np.cos(x), color = GREEN)
        
        self.play(Create(graph1))
        self.wait(0.5)
        
        self.play(Create(graph2))
        self.wait(0.5)
        
        tracker = ValueTracker(-3)
        
        dot1 = always_redraw(
            lambda: Dot(
                axes.c2p(
                tracker.get_value(),
                np.sin(tracker.get_value())
            ), 
            color=RED
            )
        )
        
        dot2 = always_redraw(
            lambda: Dot(
                axes.c2p(
                tracker.get_value(),
                np.cos(tracker.get_value())
            ), 
            color=ORANGE
            )
        )
        
        slope_value1 = always_redraw(
            lambda: DecimalNumber(
                np.sin(tracker.get_value()),
                num_decimal_places=2,
            ).next_to(dot1, UP)
        )
        
        slope_value2 = always_redraw(
            lambda: DecimalNumber(
                np.cos(tracker.get_value()),
                num_decimal_places=2,
            ).next_to(dot2, DOWN)
        )
        
        self.play(Create(dot1), Create(dot2))
        self.wait(0.5)
        
        self.add(slope_value1, slope_value2)
        
        self.play(tracker.animate.set_value(3), run_time=5)
        self.wait(0.5)