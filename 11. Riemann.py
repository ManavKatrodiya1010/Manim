from manim import *
import numpy as np
from scipy.ndimage import label

class RiemannDemo(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 6, 1],
            axis_config={"include_numbers": True},
        )

        graph = axes.plot(lambda x: x**2 / 2, color=BLUE)

        self.play(Create(axes))
        self.play(Create(graph))
        self.wait(0.5)
        
        reimann_rect = axes.get_riemann_rectangles(
            graph, 
            x_range=[0, 5], 
            dx=0.5, 
            stroke_width=0.5, 
            fill_opacity=0.5
        )
        
        self.play(Create(reimann_rect))
        self.wait(0.5)

class RiemannImprove(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 6, 1],
            axis_config={"include_numbers": True},
        )

        graph = axes.plot(lambda x: x**2 / 2, color=BLUE)

        self.play(Create(axes))
        self.wait(0.5)
        self.play(Create(graph))
        self.wait(0.5)
        
        dx_values = [1, 0.5, 0.25, 0.1]
        
        for dx in dx_values:
            rects = axes.get_riemann_rectangles(
                graph, 
                x_range=[0, 5], 
                dx=dx, 
                stroke_width=0.5, 
                fill_opacity=0.3
            )
        
            self.play(Create(rects))
            self.wait(1)
            self.play(FadeOut(rects))
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 4, 1],
            axis_config={"include_numbers": True},
        )
        self.play(Create(axes))
        self.wait(0.5)
               
        graph = axes.plot(lambda x : np.sin(x), x_range=[0, PI], color=GREEN)
        self.play(Create(graph))
        self.wait(0.5)
        
        reimann_rect = axes.get_riemann_rectangles(
            graph,
            x_range=[0, PI],
            dx = 0.3,
            color=BLUE,
            fill_opacity=0.6
        )
        
        self.play(Create(reimann_rect))
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 5, 1],
            axis_config={"include_numbers": True},
        )

        graph = axes.plot(lambda x: x, color=WHITE)
        
        self.play(Create(axes), Create(graph))
        self.wait(0.5)
        
        left_rects = axes.get_riemann_rectangles(
            graph,
            x_range=[0, 4],
            dx=0.5,
            input_sample_type="left",
            color=RED,
            fill_opacity=0.6
        )
        self.play(Create(left_rects))
        self.wait(0.5)
        
        right_rects = axes.get_riemann_rectangles(
            graph,
            x_range=[0, 4],
            dx=0.5,
            input_sample_type="right",
            color=BLUE,
            fill_opacity=0.6
        )
        
        self.play(Transform(left_rects, right_rects))
        self.wait(0.5)

class Task3(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 3, 1],
            y_range=[0, 9, 1],
            axis_config={"include_numbers": True},
        )

        graph = axes.plot(lambda x: x**2, color=WHITE)

        self.play(Create(axes), Create(graph))
        self.wait(0.5)

        dx_tracker = ValueTracker(1)

        rectangles = always_redraw(
            lambda: axes.get_riemann_rectangles(
                graph,
                x_range=[0, 3],
                dx=dx_tracker.get_value(),
                color=BLUE,
                fill_opacity=0.6,
                stroke_width=0.5,
            )
        )

        self.add(rectangles)
        
        label = MathTex(r"\int_0^3 x^2 \, dx")
        label.to_edge(UP)

        self.play(Write(label))

        self.play(dx_tracker.animate.set_value(0.1), run_time=4)
        self.wait(2)