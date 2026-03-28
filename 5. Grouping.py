from manim import *

class GroupExample(Scene):
    def construct(self):
        cr = Circle(radius=1)
        sq = Square(side_length=2)
        tr = Triangle().scale(2)
        
        grp = VGroup(cr, sq, tr)
        grp.arrange(RIGHT, buff=1)
        
        self.play(Create(grp))
        self.wait(0.5)
        
        self.play(grp.animate.arrange(DOWN, buff=0.5))
        self.wait(0.5)
        
        self.play(grp.animate.arrange_in_grid(rows=2, cols=2))
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        cr1 = Circle(radius=2)
        cr2 = Circle(radius=2)
        cr3 = Circle(radius=2)
        
        grp = VGroup(cr1, cr2, cr3)
        grp.arrange(RIGHT, buff=1)
        self.play(Create(grp))
        self.wait(0.5)
        
        self.play(grp.animate.arrange(DOWN, buff=1))
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        cr = Circle(radius=1)
        sq = Square(side_length=2)
        tr = Triangle().scale(2)
        
        grp = VGroup(cr, sq, tr)
        grp.arrange(RIGHT, buff=1)
        self.play(Create(grp))
        self.wait(0.5)
        
        self.play(grp.animate.move_to(LEFT * 3))
        self.wait(0.5)
        
        self.play(grp.animate.scale(0.7))
        self.wait(0.5)

class Task3(Scene):
    def construct(self):
        text1 = Text("1")
        text2 = Text("2")
        text3 = Text("3")
        text4 = Text("4")
        
        grp = VGroup(text1, text2, text3, text4)
        grp.arrange_in_grid(rows=2, cols=2, buff=0.5)
        self.play(Create(grp))
        self.wait(0.5)

class Task4(Scene):
    def construct(self):
        text1 = Text("Text 1")
        text2 = Text("Text 2")
        cr = Circle()
        
        grp = VGroup(text1, text2, cr)
        grp.arrange(RIGHT, buff=0.5)
        self.play(Create(grp))
        self.wait(0.5)