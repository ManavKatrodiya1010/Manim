from pydoc import text
from manim import *

class PositionDemo(Scene):
    def construct(self):
        plane = NumberPlane()
        self.play(Create(plane))
        self.wait(0.5)

        circle = Circle().shift(LEFT*2)
        text = Text("Hello").next_to(circle, RIGHT)

        self.play(Create(circle), Create(text))
        self.wait(0.5)

class Task(Scene):
    def construct(self):
        plane = NumberPlane()
        self.play(Create(plane))
        self.wait(0.5)
        
        cr = Circle()
        cr.to_edge(UP + LEFT)
        self.play(Create(cr))
        self.wait(0.5)
        
        text = Text("Circle")
        text.next_to(cr, DOWN)
        self.play(Create(text))
        self.wait(0.5)
        
        cr.shift(RIGHT * 2)
        text.shift(RIGHT * 2)
        self.wait(0.5)