from manim import *

class Transformation(Scene):
    def construct(self):
        cr = Circle(radius=1.5)
        sq = Square(side_length=3)
        self.play(Create(cr))
        self.wait(0.5)
        
        self.play(ReplacementTransform(cr, sq))
        self.wait(0.5)
        sq.shift(RIGHT * 2)
        self.wait(0.5)
        
        self.play(sq.animate.shift(UP * 2))
        self.wait(0.5)

class RotateTransformation(Scene):
    def construct(self):
        sq = Square()
        self.play(Create(sq))
        self.wait(0.5)
        
        self.play(sq.animate.move_to(UP * 2))
        self.wait(0.5)
        
        self.play(sq.animate.rotate(PI/2))
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        cr = Circle(radius=2)
        self.play(Create(cr))
        self.wait(0.5)  
        
        sq = Square(side_length=3)
        self.play(ReplacementTransform(cr, sq))
        self.wait(0.5)
        
        tr = Triangle()
        self.play(ReplacementTransform(sq, tr))
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        sq = Square(side_length=2)
        self.play(Create(sq))
        self.wait(0.5)
        
        self.play(sq.animate.move_to(UP * 2))
        self.wait(0.5)
        
        self.play(sq.animate.rotate(PI/4))
        self.wait(0.5)
        
        self.play(sq.animate.move_to(RIGHT * 2))
        self.wait(0.5)

class Task3(Scene):
    def construct(self):
        text1 = Text("Manim")
        text2 = Text("Animations")
        text3 = Text("Transformations")
        
        self.play(Write(text1))
        self.wait(0.5)
        
        self.play(ReplacementTransform(text1, text2))
        self.wait(0.5)
        
        self.play(ReplacementTransform(text2, text3))
        self.wait(0.5)

class Task4(Scene):
    def construct(self):
        text = Text("Learning Manim")
        self.play(Write(text))
        self.wait(0.5)
        
        cr = Circle(radius=2)
        self.play(ReplacementTransform(text, cr))
        self.wait(0.5)
        
        self.play(cr.animate.move_to(UP * 2))
        self.wait(0.5)
        
        sq = Square(side_length=3)
        self.play(ReplacementTransform(cr, sq))
        self.wait(0.5)
        
        self.play(sq.animate.scale(2))
        self.wait(0.5)