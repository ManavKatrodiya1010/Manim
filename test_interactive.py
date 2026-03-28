from manimlib import *

class Test(InteractiveScene):
    def construct(self):
        circle = Circle()
        square = Square()

        text = Text("Hello Manim", font_size=72)
        text.to_edge(UP)

        self.play(Write(text, run_time=3))

        self.play(Transform(
            text[0], circle, run_time=5
        ))

        self.embed()