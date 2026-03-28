from manim import *

class HelloManim(Scene):
    def construct(self):
        text1 = Text("Hello Manim")
        self.play(Write(text1))
        self.wait(1)

class Task1(Scene):
    def construct(self):
        text1 = Text("Hello Manim")
        text2 = Text("Learning Manim")
        text3 = Text("Lets do math")
        
        self.play(Write(text1))
        self.wait(1)
        
        self.play(Transform(text1, text2))
        self.wait(1)
        
        self.play(Transform(text1, text3))
        self.wait(1)

class Task2(Scene):
    def construct(self):
        text1 = Text("Hello Manim")
        self.play(Write(text1))
        self.wait(1)
        
        self.play(text1.animate.to_edge(UP))
        self.wait(1)
        self.play(text1.animate.to_edge(DOWN))
        self.wait(1)

class Task3(Scene):
    def construct(self):
        text = Text("Hello Manim")
        self.play(Write(text))
        self.wait(1)
        
        self.play(text.animate.set_color(RED))
        self.wait(1)
        self.play(text.animate.set_color(BLUE))
        self.wait(1)
        
class Task4(Scene):
    def construct(self):
        text = Text("Hello Manim")
        self.play(Write(text))
        self.wait(1)
        
        self.play(text.animate.scale(2))
        self.wait(1)
        self.play(text.animate.scale(0.5))
        self.wait(1)

class Task5(Scene):
    def construct(self):
        text1 = Text("Text 1").to_edge(LEFT)
        text2 = Text("Text 2").to_edge(RIGHT)
        
        self.play(Write(text1), Write(text2))
        self.wait(2)