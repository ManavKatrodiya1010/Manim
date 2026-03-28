from manim import *
import numpy as np

class IntegrationDemo(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 5, 1],
            axis_config={"include_numbers": True},
        )
        
        self.play(Create(axes))
        self.wait(0.5)
        
        graph = axes.plot(lambda x: x**2/4, color=BLUE)
        
        self.play(Create(graph))
        self.wait(0.5)
        
        area = axes.get_area(
            graph,
            x_range=[-3, 3],
            color=GREEN,
            opacity=0.5
        )
        self.play(FadeIn(area))
        self.wait(0.5)

class DynamicIntegration(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 5, 1],
            axis_config={"include_numbers": True},
        )
        self.play(Create(axes))
        self.wait(0.5)
        
        graph = axes.plot(lambda x: x**2/4, color=BLUE)
        
        self.play(Create(graph))
        self.wait(0.5)
        
        tracker = ValueTracker(-3)
        
        area = always_redraw(
            lambda: axes.get_area(
                graph,
                x_range=[-3, tracker.get_value()],
                color=GREEN,
            )
        )
        self.play(FadeIn(area))
        self.wait(0.5)
        
        self.play(tracker.animate.set_value(3), run_time=5)
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-6, 6, 1],
            y_range=[0, 10, 1],
            axis_config={"include_numbers": True},
        )
        
        self.play(Create(axes))
        self.wait(0.5)
        
        title = Text("Area Under Curve").to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        graph = axes.plot(lambda x: x**2, x_range=[0, 3], color=BLUE)
        self.play(Create(graph))
        self.wait(0.5)
        
        tracker = ValueTracker(0)
        area = always_redraw(
            lambda: axes.get_area(
                graph,
                x_range=[0, tracker.get_value()],
                color=YELLOW,
                opacity=0.5
            )
        )
        self.play(FadeIn(area))
        self.wait(0.5)
        
        self.play(tracker.animate.set_value(3), run_time=5)
        self.wait(0.5)


class Task2(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-6, 6, 1],
            y_range=[-3, 3, 1],
            axis_config={"include_numbers": True},
        )
        self.play(Create(axes))
        self.wait(0.5)
        
        graph = axes.plot(lambda x: np.sin(x), x_range=[0, 3],color=BLUE)
        self.play(Create(graph))
        self.wait(0.5)
        
        tracker = ValueTracker(0)
        
        area = always_redraw(
            lambda: axes.get_area(
                graph,
                x_range=[0, tracker.get_value()],
                color=YELLOW,
                opacity=0.5
            )
        )
        self.play(FadeIn(area))
        self.wait(0.5)
        
        self.play(tracker.animate.set_value(3), run_time=5)
        self.wait(0.5)