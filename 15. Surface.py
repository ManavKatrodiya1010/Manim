from manim import *
import numpy as np

class SurfaceIntro(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes(
            x_length = 6,
            y_length = 6,
            z_length = 4,
        )
        surface = Surface(
            lambda u, v: np.array([u, v, u**2 + v**2]),
            u_range = [-1, 1],
            v_range = [-1, 1],
            resolution = (20, 20)
        )

        self.set_camera_orientation(
            phi = 65*DEGREES, 
            theta = 45*DEGREES
        )

        self.play(Create(axes))
        self.wait(0.5)

        self.play(Create(surface))
        self.wait(2)

        self.begin_ambient_camera_rotation(rate = 0.5)
        self.wait(5)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class Task1(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes(
            x_length = 6,
            y_length = 6,
            z_length = 4
        )

        surface = Surface(
            lambda u, v : np.array([u, v, np.sin(u) + np.cos(v)]),
            u_range = [-4, 4],
            v_range = [-4, 4],
            resolution = (30, 30)
        )

        self.set_camera_orientation(
            phi = 65*DEGREES, 
            theta = 45*DEGREES
        )

        self.play(Create(axes))
        self.wait(0.5)

        self.play(Create(surface))
        self.wait(0.5)

        self.begin_ambient_camera_rotation(rate = 0.5)
        self.wait(5)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class Task2(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes(
            x_length = 6,
            y_length = 6,
            z_length = 4
        )

        surface = Surface(
            lambda u, v : np.array([u, v, u**2 - v**2]),
            u_range = [-2, 2],
            v_range = [-2, 2],
            resolution = (20, 20)
        )

        self.set_camera_orientation(
            phi = 65*DEGREES, 
            theta = 45*DEGREES
        )

        self.play(Create(axes))
        self.wait(0.5)

        self.play(Create(surface))
        self.wait(0.5)

        self.begin_ambient_camera_rotation(rate = 0.5)
        self.wait(5)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class SurfaceShowcase(ThreeDScene):
    def construct(self):

        def create_surface(func, eq_text, min_range, max_range):

            self.set_camera_orientation(phi = 65*DEGREES, theta = 45*DEGREES)

            axes = ThreeDAxes()

            surface = Surface(
                func,
                u_range = [min_range, max_range],
                v_range = [min_range, max_range],
                resolution = (20, 20)
            )

            text = MathTex(eq_text).scale(0.8)
            text.to_edge(DOWN, buff=0.5)

            self.play(Create(axes))
            self.wait(0.5)

            self.play(Create(surface))
            self.wait(0.5)

            self.add_fixed_in_frame_mobjects(text)

            self.play(Write(text))
            self.wait(0.5)

            self.begin_ambient_camera_rotation(rate = 0.5)
            self.wait(5)

            self.stop_ambient_camera_rotation()
            self.wait(0.5)

            self.play(FadeOut(axes, surface, text))
            self.wait(0.5)

        
        create_surface(
            lambda u, v: np.array([u, v, u**2 + v**2]),
            "z = x^2 + y^2",
            -1, 1
        )

        create_surface(
            lambda u, v: np.array([u, v, np.sin(u) + np.cos(v)]),
            "z = \\sin(x)+\\cos(y)",
            -2, 2
        )

        create_surface(
            lambda u, v: np.array([u, v, u**2 - v**2]),
            "z = x^2 - y^2",
            -2, 2
        )

        create_surface(
            lambda u, v: np.array([u, v, np.sin(u*v)]),
            "z = \\sin(xy)",
            -2, 2
        )