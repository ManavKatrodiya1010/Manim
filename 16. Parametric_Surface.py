from manim import *
import numpy as np

class ParametricSurfaceDemo(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()

        surface = Surface(
            lambda u, v: np.array([u, v, np.sin(u) * np.cos(v)]),
            u_range = [-2, 2],
            v_range = [-2, 2],
            resolution = (32, 32)
        )

        # 1. Create the text
        text = MathTex("z = \\sin(x)\\cos(y)").scale(0.8)
        
        # 2. Lock it to the screen first
        self.add_fixed_in_frame_mobjects(text)
        
        # 3. Now position it (no rotation needed for screen-flat text)
        text.to_edge(DOWN, buff=0.5)

        # Set 3D view
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES)

        # Animation Sequence
        self.play(Create(axes))
        self.wait(0.5)

        self.play(Create(surface))
        self.wait(0.5)

        self.play(Write(text))
        self.wait(0.5)

        # The text will now stay static while the world rotates
        self.begin_ambient_camera_rotation(rate=0.5)
        self.wait(5)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class Task1(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()

        # Create a parametric surface
        surface = Surface(
            lambda u, v: np.array([u, v, 0]),
            u_range=[-2, 2],
            v_range=[-2, 2],
            resolution=(32, 32)
        )
        
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES)

        self.play(Create(axes))
        self.wait(0.5)
        
        self.play(Create(surface))
        self.wait(0.5)
        
        self.begin_ambient_camera_rotation(rate=0.5)
        self.wait(5)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class Task2(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()

        surface = Surface(
            lambda u, v: np.array([u, v, u**2 + v**2]),
            u_range=[-2, 2],
            v_range=[-2, 2],
            resolution=(32, 32)
        )
        
        text = MathTex("z = x^2 + y^2").scale(0.8)
        self.add_fixed_in_frame_mobjects(text)
        text.to_edge(DOWN, buff=0.5)
        
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES)

        self.play(Create(axes))
        self.wait(0.5)
        
        self.play(Create(surface))
        self.wait(0.5)
        
        self.play(Write(text))
        self.wait(0.5)

        self.begin_ambient_camera_rotation(rate=0.5)
        self.wait(5)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class Task3(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()

        surface = Surface(
            lambda u, v: np.array([u, v, np.sin(u) + np.cos(v)]),
            u_range=[-2, 2],
            v_range=[-2, 2],
            resolution=(32, 32)
        )
        
        text = MathTex("z = \\sin(x) + \\cos(y)").scale(0.8)
        self.add_fixed_in_frame_mobjects(text)
        text.to_edge(DOWN, buff=0.5)
        
        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES)

        self.play(Create(axes))
        self.wait(0.5)
        
        self.play(Create(surface))
        self.wait(0.5)
        
        self.play(Write(text))
        self.wait(0.5)

        self.begin_ambient_camera_rotation(rate=0.5)
        self.wait(5)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)