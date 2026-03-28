from manim import *

class StraggeredExample1(Scene):
    def construct(self):
        cr = Circle()
        sq = Square()
        tr = Triangle()
        
        self.play(
            AnimationGroup(
                Create(cr),
                Create(sq),
                Create(tr),
                lag_ratio=0.5
                
            )
        )
        self.wait(0.5)

class StraggeredExample2(Scene):
    def construct(self):
        shapes = VGroup(
            Circle(),
            Square(),
            Triangle().scale(1.5)
        ).arrange(RIGHT, buff=1)
        
        self.play(
            LaggedStart(
                *[Create(shape) for shape in shapes],
                lag_ratio=0.4
            )
        )
        self.wait(0.5)

class Task1(Scene):
    def construct(self):
        
        circles = VGroup(
            *[Circle() for _ in range(5)]
        ).arrange(RIGHT, buff=0.8)
        
        self.play(
            LaggedStart(
                *[Create(circle) for circle in circles],
                lag_ratio=0.5
            )
        )
        self.wait(0.5)

class Task2(Scene):
    def construct(self):
        shapes = VGroup(
            Circle(),
            Square(),
            Triangle().scale(1.5)
        ).arrange(RIGHT, buff=0.8)
        
        self.play(
            *[Create(shape) for shape in shapes]
            )
        self.wait(0.5)
        
        self.play(
            *[FadeOut(shape) for shape in shapes]
            )
        self.wait(0.5)
        
        self.play(
            LaggedStart(
                *[Create(shape) for shape in shapes],
                lag_ratio=0.5
            )
        )
        self.wait(0.5)

class Task3(Scene):
    def construct(self):
        texts = VGroup(
            Text("1"),
            Text("2"),
            Text("3"),
            Text("4"),
            Text("5")
        ).arrange(RIGHT, buff=0.6)
        
        self.play(
            LaggedStart(
                *[Create(text) for text in texts],
                lag_ratio=0.3
            )
        )
        self.wait(0.5)

class Task4(Scene):
    def construct(self):
        shapes = VGroup(
            Circle(),
            Circle(),
            Square(),
            Square(),
            Triangle(),
            Triangle()
        ).arrange(RIGHT, buff=0.2)
        
        self.play(
            LaggedStart(
                *[Create(shape) for shape in shapes],
                lag_ratio=0.25
            )
        )
        self.wait(0.5)

class Task5(Scene):
    def construct(self):
       shapes = VGroup(
            Circle(),
            Circle(),
            Circle(),
            Circle()
        ).arrange(RIGHT, buff=0.2)
       
       self.play(
           *[Create(shape) for shape in shapes]
       )
       self.wait(0.3)
       
       self.play(
           LaggedStart(
               *[FadeOut(shape) for shape in shapes],
               lag_ratio=0.25
           )
       )
       self.wait(0.3)

class Task6(Scene):
    def construct(self):
        shapes = VGroup(
            Square(),
            Square(),
            Square(),
            Square(),
            Square(),
        ).arrange(DOWN, buff=0.5)
        
        self.play(
            LaggedStart(
                *[FadeIn(shape, shift=LEFT) for shape in shapes],
                lag_ratio=0.2
            )
        )
        self.wait(0.5)

class Task7(Scene):
    def construct(self):
        shapes1 = VGroup(
            Circle(),
            Circle(),
            Circle()
        ).arrange(RIGHT, buff=0.2)
        shapes2 = VGroup(
            Square(),
            Square(),
            Square()
        ).arrange(RIGHT, buff=0.2)
        shapes2.move_to(shapes1)
        
        self.play(
            *[Create(shape) for shape in shapes1]
        )
        self.wait(0.5)
        
        self.play(
            LaggedStart(
                *[ReplacementTransform(cr, sq) for cr, sq in zip(shapes1, shapes2)],
                lag_ratio=0.2
            )            
        )
        self.wait(0.5)

class Task8(Scene):
    def construct(self):
        pairs = VGroup()
        
        for letter in ["A", "B", "C"]:
            cr = Circle()
            text = Text(letter)
            text.move_to(cr.get_center())
            
            pair = VGroup(cr, text)
            pairs.add(pair)
            
        pairs.arrange(RIGHT, buff=1)
        
        self.play(
            LaggedStart(
                *[FadeIn(pair) for pair in pairs],
                lag_ratio=0.2
            )
        )
        self.wait(0.5)

class Task9(Scene):
    def construct(self):
        dots = VGroup()
        
        for i in range(7):
            dot = Dot()
            
            dot.shift(RIGHT * i)
            
            if i%2 == 0:
                dot.shift(UP * 0.5)
            else:
                dot.shift(DOWN * 0.5)
            
            dot.set_color(BLUE if i%2 == 0 else RED)
        
            dots.add(dot)
        
        dots.move_to(ORIGIN)
        
        self.play(
            LaggedStart(
                *[FadeIn(dot) for dot in dots],
                lag_ratio=0.2
            )
        )
        self.wait(0.5)