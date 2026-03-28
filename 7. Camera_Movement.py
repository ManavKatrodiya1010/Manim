from manim import *


class CameraIntro(MovingCameraScene):
    def construct(self):
        cr = Circle()

        self.play(Create(cr))
        self.wait(0.5)

        self.play(self.camera.frame.animate.scale(0.5))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(cr))
        self.wait(0.5)

        self.play(
            self.camera.frame.animate
            .move_to(cr)
            .scale(0.6)
        )
        self.wait(0.5)


class CameraIntro2(MovingCameraScene):
    def construct(self):
        sq = Square().shift(UP * 2)
        self.play(Create(sq))
        self.wait(0.5)

        self.play(
            self.camera.frame.animate.move_to(sq).scale(0.5)
        )
        self.wait(0.5)


class CameraIntro3(MovingCameraScene):
    def construct(self):
        cr = Circle()
        self.play(Create(cr))
        self.wait(0.5)

        self.play(
            self.camera.frame.animate.scale(0.5)
        )
        self.wait(0.5)

        self.play(
            self.camera.frame.animate.scale(2)
        )
        self.wait(0.5)


class CameraIntro4(MovingCameraScene):
    def construct(self):
        cr = Circle().shift(LEFT * 4)
        sq = Square()
        tr = Triangle().shift(RIGHT * 4)

        self.play(Create(cr), Create(sq), Create(tr))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(cr))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(sq))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(tr))
        self.wait(0.5)


class CameraIntro5(MovingCameraScene):
    def construct(self):
        rt = Rectangle(width=10, height=10, fill_color=WHITE)
        dot = Dot().move_to(rt.get_corner(UR))

        self.play(Create(rt), Create(dot))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(dot).scale(0.4))
        self.wait(0.5)


class CameraIntro6(MovingCameraScene):
    def construct(self):
        dot = Dot().shift(LEFT * 4)
        self.play(Create(dot))
        self.wait(0.5)

        self.camera.frame.add_updater(lambda x: x.move_to(dot))
        self.wait(0.5)

        self.play(dot.animate.shift(RIGHT * 8), run_time=4)
        self.wait(0.5)

        self.camera.frame.clear_updaters()


class CameraIntro7(MovingCameraScene):
    def construct(self):
        original_frame = self.camera.frame.copy()

        cr = Circle().shift(RIGHT * 3)
        self.play(Create(cr))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(cr).scale(0.5))
        self.wait(0.5)

        self.play(Transform(self.camera.frame, original_frame))
        self.wait(0.5)


class Task1(MovingCameraScene):
    def construct(self):
        cr = Circle().shift(UL * 2)
        sq = Square().shift(UR * 2)
        tr = Triangle().shift(DL * 2)
        rt = Rectangle(width=3, height=1, fill_color=WHITE).shift(DR * 2)

        self.play(Create(cr), Create(sq), Create(tr), Create(rt))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(cr))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(sq))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(tr))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(rt))
        self.wait(0.5)


class Task2(MovingCameraScene):
    def construct(self):
        original_frame = self.camera.frame.copy()

        rt = Rectangle(width=8, height=4, fill_color=WHITE)

        dots = VGroup(
            *[Dot() for _ in range(5)],
        ).arrange(RIGHT, buff=1)
        dots.move_to(rt.get_center())

        self.play(Create(rt), Create(dots))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(rt).scale(0.8))
        self.wait(0.5)

        self.play(self.camera.frame.animate.move_to(dots[2]).scale(0.5))
        self.wait(0.5)

        self.play(Transform(self.camera.frame, original_frame))
        self.wait(0.5)


class Task3(MovingCameraScene):
    def construct(self):
        dot = Dot().shift(LEFT * 4)
        sq = Square().shift(UP * 2) # just refference to know that camera is moving
        self.play(Create(dot), Create(sq))
        self.wait(0.5)

        self.camera.frame.add_updater(
            lambda x: x.move_to(dot)
        )
        self.play(dot.animate.shift(RIGHT * 4), run_time=3)
        self.wait(0.5)

        self.camera.frame.clear_updaters()

        self.play(dot.animate.shift(RIGHT * 3), run_time=3)
        self.wait(0.5)

class Task4(MovingCameraScene):
    def construct(self):
        dot = Dot()
        sq = Square(side_length=4)

        shapes = VGroup(
            Circle(), Square(), Triangle(),
            Circle(), Square(), Triangle(),
        ).arrange_in_grid(rows=2, cols=3, buff=1)

        self.camera.frame.scale(0.3)
        self.camera.frame.move_to(dot)
        self.add(dot)

        self.play(self.camera.frame.animate.scale(3))
        self.play(Create(sq))
        self.wait(0.5)

class Task5(MovingCameraScene):
    def construct(self):
        original_frame = self.camera.frame.copy()

        shapes = VGroup(
            Circle(), Square(), Triangle(),
        ).arrange(RIGHT, buff=1)

        self.play(Create(shapes))
        self.wait(0.5)

        for shape in shapes:
            self.play(
                self.camera.frame.animate.move_to(shape).scale(0.6),
                shape.animate.scale(0.5),
                run_time=2,
            )
            self.wait(0.5)

        self.play(
            *[shape.animate.scale(1/1.5) for shape in shapes]
        )

        self.play(Transform(self.camera.frame, original_frame))
        self.wait(0.5)