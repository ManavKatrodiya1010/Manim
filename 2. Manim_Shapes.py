from manim import *

class BasicCircle(Scene):
    def construct(self):
        circle = Circle(color=BLUE, radius=2)
        self.play(Create(circle))
        self.wait(0.5)

class BasicSquare(Scene):
    def construct(self):
        square = Square(color=RED, side_length=3)
        self.play(Create(square))
        self.wait(0.5)

class BasicTriangle(Scene):
    def construct(self):
        triangle = Triangle(color=GREEN)
        self.play(Create(triangle))
        self.wait(0.5)

class BasicRectangle(Scene):
    def construct(self):
        rectangle = Rectangle(color=YELLOW, width=4, height=2)
        self.play(Create(rectangle))
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        circle = Circle(color=BLUE, radius=2)
        self.play(Create(circle))
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        sq = Square(color=RED, side_length=3)
        self.play(Create(sq))
        self.wait(0.5)
        self.play(FadeOut(sq))
        self.wait(0.5)
        
        
        tr = Triangle(color=GREEN)
        self.play(Create(tr))
        self.wait(0.5)

class Task3(Scene):
    def construct(self):
        cr = Circle(color=ORANGE, radius=1.5)
        self.play(Create(cr))
        self.wait(1)
        
        self.play(ApplyMethod(cr.shift, LEFT * 5))
        self.wait(0.5)
        
        tr = Triangle(color=WHITE)
        self.play(Create(tr))
        self.wait(0.5)
        self.play(ApplyMethod(tr.shift, RIGHT * 5))
        self.wait(1)
        
        sq = Square(color=PURPLE, side_length=2)
        self.play(Create(sq))
        self.wait(0.5)

class Task4(Scene):
    def construct(self):
        rec = Rectangle(color=BLUE, width=6, height=2)
        self.play(Create(rec))
        self.wait(0.5)
        self.play(rec.animate.scale(1.5))
        self.wait(0.5)

class Task5(Scene):
    def construct(self):
        circle = Circle(color=GREEN, radius=1)
        square = Square(color=RED, side_length=2)
        
        self.play(Create(circle), Create(square))
        self.wait(0.5)

class Task6(Scene):
    def construct(self):
        cr = Circle()
        self.play(Create(cr))
        self.wait(1)
        self.play(FadeOut(cr))
        self.wait(0.5)

class Task7(Scene):
    def construct(self):
        cr = Circle(color=WHITE, radius=1)
        self.play(Create(cr))
        self.wait(0.5)
        
        sq = Square(color=WHITE, side_length=2)
        self.play(Create(sq))
        self.wait(0.5)
        
        tr = Triangle(color=WHITE)
        self.play(Create(tr))
        self.wait(0.5)
        
        self.play(FadeOut(cr), FadeOut(sq), FadeOut(tr))
        self.wait(0.5)