from manim import *
import numpy as np

class VectorFieldDemo(Scene):
    def construct(self):
        plane = NumberPlane()
        self.play(Create(plane))
        self.wait(0.5)
        
        vector_field = ArrowVectorField(
            lambda pos: np.array([-pos[1], pos[0], 0]),
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1]
        )
        
        self.play(Create(vector_field))
        self.wait(0.5)

class GradientFieldDemo(Scene):
    def construct(self):
        plane = NumberPlane()
        self.play(Create(plane))
        self.wait(0.5)

        gradient_field = ArrowVectorField(
            lambda pos: np.array([2*pos[0], 2*pos[1], 0]),
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
        )

        self.play(Create(gradient_field))
        self.wait(2)

class DynamicGradient(Scene):
    def construct(self):
        plane = NumberPlane()
        self.play(Create(plane))
        self.wait(0.5)
        
        tracker = ValueTracker(0.5)
        
        vector_field = always_redraw(
            lambda: ArrowVectorField(
                lambda pos: np.array([
                    tracker.get_value()*pos[0],
                    tracker.get_value()*pos[1],
                    0
                ]),
                x_range = [-4, 4, 1],
                y_range = [-3, 3, 1]
            )
        )
        
        self.play(Create(vector_field))
        self.play(tracker.animate.set_value(2), run_time = 4)
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        plane = NumberPlane()
        title = Text("Rotational Vector Field").to_edge(UP)
        
        self.play(Create(plane))
        self.wait(0.5)
        self.play(Create(title))
        self.wait(0.5)
        
        vector_field = ArrowVectorField(
            lambda pos: np.array([-pos[1], pos[0], 0]),
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            colors=[BLUE],
        )
        
        self.play(Create(vector_field))
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        plane = NumberPlane()
        title = Text(" Inward Field").to_edge(UP)
        origin_dot = Dot(ORIGIN, color=WHITE)
        
        self.play(Create(plane), Create(title))
        self.wait(0.5)
        self.play(FadeIn(origin_dot))   
        self.wait(0.5)
        
        vector_field = ArrowVectorField(
            lambda pos: np.array([-2*pos[0], -2*pos[1], 0]),
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            colors=[RED],
        )
        
        self.play(Create(vector_field))
        self.wait(0.5)

class Task3(Scene):
    def construct(self):
        plane = NumberPlane()
        title = Text("Gradient of x^2 + y^2").scale(0.5).to_edge(UP)
        
        self.play(Create(plane), Create(title))
        self.wait(0.5)
        
        vector_field = ArrowVectorField(
            lambda pos: np.array([2*pos[0], -2*pos[1], 0]),
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            colors=[RED],
        )
        
        self.play(Create(vector_field))
        self.wait(0.5)

class Task4(Scene):
    def construct(self):
        plane = NumberPlane()
        self.play(Create(plane))
        self.wait(0.5)

        tracker = ValueTracker(0.2)

        field = always_redraw(
            lambda: ArrowVectorField(
                lambda pos: np.array([
                    tracker.get_value()*pos[0],
                    tracker.get_value()*pos[1],
                    0
                ]),
                x_range=[-4, 4, 1],
                y_range=[-4, 4, 1],
                colors=[BLUE],
            )
        )

        self.play(Create(field))
        self.wait(0.5)

        self.play(tracker.animate.set_value(3), run_time=4)
        self.wait(0.5)

class Task5(Scene):
    def construct(self):
        plane = NumberPlane()
        self.play(Create(plane))
        self.wait(0.5)

        field = ArrowVectorField(
            lambda pos: np.array([
                np.sin(pos[1]),
                np.cos(pos[0]),
                0
            ]) * 1.5,  # scaling arrows
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            colors=[YELLOW],
        )

        self.play(Create(field))
        self.wait(2)