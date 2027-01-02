import math

from angular_controller_basics import (
    calculate_angular_velocity,
    ANGULAR_DEADBAND
)

from linear_controller_basics import (
    calculate_area_ratio,
    calculate_linear_velocity
)


def calculate_velocity_command(
    image_width,
    image_height,
    center_x,
    bbox_area,
    detected
):

    # Reject absent target
    if not detected:
        return 0.0, 0.0

    # Validate dimensions and bounding-box area
    area_ratio = calculate_area_ratio(
        image_width,
        image_height,
        bbox_area
    )

    if area_ratio is None:
        return 0.0, 0.0

    # Validate horizontal centroid
    if not math.isfinite(center_x):
        return 0.0, 0.0

    if center_x < 0 or center_x >= image_width:
        return 0.0, 0.0

    # Calculate normalized horizontal error
    img_center = image_width / 2
    e_pixel = img_center - center_x
    e_norm = e_pixel / img_center

    # Determine alignment
    aligned = abs(e_norm) <= ANGULAR_DEADBAND

    # Calculate angular velocity
    angular_velocity = calculate_angular_velocity(
        image_width,
        center_x,
        detected
    )

    # Calculate linear velocity
    linear_velocity = calculate_linear_velocity(
        image_width,
        image_height,
        bbox_area,
        detected,
        aligned
    )

    return linear_velocity, angular_velocity


if __name__ == "__main__":

    print(calculate_velocity_command(640, 480, 160, 10000, True))
    print(calculate_velocity_command(640, 480, 480, 10000, True))
    print(calculate_velocity_command(640, 480, 320, 6144, True))
    print(calculate_velocity_command(640, 480, 320, 30720, True))
    print(calculate_velocity_command(640, 480, 320, 46080, True))
    print(calculate_velocity_command(640, 480, 0, 0, False))
    print(calculate_velocity_command(640, 480, 900, 10000, True))
    print(calculate_velocity_command(640, 480, 160, 400000, True))