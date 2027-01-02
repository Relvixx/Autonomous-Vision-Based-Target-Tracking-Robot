import math
from tracking_controller_basics import calculate_velocity_command


test_cases = [
    ("Target left", (640, 480, 160, 10000, True), (0.0, 0.25)),

    ("Target right", (640, 480, 480, 10000, True), (0.0, -0.25)),

    ("Forward saturation", (640, 480, 320, 6144, True), (0.1, 0.0)),

    ("Proportional forward", (640, 480, 320, 30720, True), (0.05, 0.0)),

    ("Desired area reached", (640, 480, 320, 46080, True), (0.0, 0.0)),

    ("Target absent", (640, 480, 0, 0, False), (0.0, 0.0)),

    ("Invalid centroid", (640, 480, 900, 10000, True), (0.0, 0.0)),

    ("Invalid area", (640, 480, 160, 400000, True), (0.0, 0.0)),

    ("Deadband boundary", (640, 480, 304, 6144, True), (0.1, 0.0)),

    ("Outside deadband", (640, 480, 303, 6144, True), (0.0, 0.0265625)),

    ("Different resolution", (1280, 960, 640, 122880, True), (0.05, 0.0)),

    ("Target recovery", (640, 480, 320, 6144, True), (0.1, 0.0)),
]


for name, inputs, expected in test_cases:

    result = calculate_velocity_command(*inputs)

    assert math.isclose(
        result[0], expected[0], abs_tol=1e-9
    ), f"{name}: incorrect linear velocity"

    assert math.isclose(
        result[1], expected[1], abs_tol=1e-9
    ), f"{name}: incorrect angular velocity"

    print(f"PASS: {name}")


print(f"\nAll {len(test_cases)} tests passed!")