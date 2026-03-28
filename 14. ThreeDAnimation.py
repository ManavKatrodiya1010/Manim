from manim import *

class ThreeDAnimationIntro(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        cube = Cube()

        self.play(Create(axes))
        self.wait(0.5)

        self.play(Create(cube))
        self.wait(0.5)

        self.move_camera(phi = 75 * DEGREES, theta = 30 * DEGREES)
        self.wait(0.5)

        self.begin_ambient_camera_rotation(rate = 0.5)
        self.wait(3)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class Task1(ThreeDScene):
    def construct(self):

        axes = ThreeDAxes()
        sphere = Sphere(color = RED)

        self.set_camera_orientation(phi = 75 * DEGREES, theta = 30 * DEGREES)

        self.play(Create(axes))
        self.wait(0.5)

        self.play(Create(sphere))
        self.wait(0.5)

        self.begin_ambient_camera_rotation(rate = 0.5)
        self.wait(3)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class Task2(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        cube = Cube().shift(LEFT * 3)
        sphere = Sphere().shift(RIGHT * 3)
        cone = Cone().shift(UP * 2)

        self.set_camera_orientation(phi = 75 * DEGREES, theta = 30 * DEGREES)

        self.play(Create(axes))
        self.wait(0.5)

        self.play(Create(cube))
        self.wait(0.5)

        self.play(Create(sphere))
        self.wait(0.5)

        self.play(Create(cone))
        self.wait(0.5)

        self.begin_ambient_camera_rotation(rate = 0.5)
        self.wait(5)

        self.stop_ambient_camera_rotation()
        self.wait(0.5)

class Task3(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        cube = Cube(color=BLUE, fill_opacity=0.5)

        self.set_camera_orientation(phi=90 * DEGREES, theta=-90 * DEGREES)
        self.play(Create(axes))
        self.wait(0.5)

        self.play(Create(cube))
        self.wait(0.5)

        self.move_camera(phi=75 * DEGREES, theta=30 * DEGREES, run_time=2)
        self.wait(2)

        self.move_camera(phi=0 * DEGREES, theta=-90 * DEGREES, run_time=2)
        self.wait(0.5)

class Task4(ThreeDScene):
    def construct(self):
        cube = Cube()

        self.set_camera_orientation(phi=90 * DEGREES, theta= 30 * DEGREES)

        self.play(Create(cube))
        self.wait(0.5)

        self.play(Rotate(cube, angle = 90 * DEGREES, axis=UP), run_time=3)
        self.wait(0.5)

class Task5(ThreeDScene):
    def construct(self):
        shapes = VGroup(
            Cube(), 
            Sphere(), 
            Cone()
        ).arrange(RIGHT, buff = 1)

        self.set_camera_orientation(phi=90 * DEGREES, theta= 30 * DEGREES)

        self.play(
            *[Create(shape) for shape in shapes]
        )
        self.wait(0.5)

        self.play(
            Rotate(shapes[0], angle = 90 * DEGREES, axis=UP),
            Rotate(shapes[1], angle = 90 * DEGREES, axis=RIGHT),
            Rotate(shapes[2], angle = 90 * DEGREES, axis=OUT), 
            run_time=3
        )
        self.wait(0.5)