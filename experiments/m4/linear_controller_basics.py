import math


def calculate_area_ratio(image_width, image_height, bbox_area):

    # TODO 1: Validate finite numerical values
    if not all(math.isfinite(value) for value in (image_width, image_height, bbox_area)):
        return None

    # TODO 2: Reject zero or negative image dimensions
    if image_width <= 0:
        return None
    elif image_height <= 0:
        return None
    elif bbox_area <= 0:
        return None

    # TODO 3: Calculate total image area
    image_area = image_width * image_height

    # TODO 4: Reject bbox_area <= 0 or bbox_area > image_area
    if bbox_area > image_area:
        return None

    # TODO 5: Calculate normalized bounding-box area
    area_ratio = bbox_area / image_area

    return area_ratio


def calculate_linear_velocity(
    image_width,
    image_height,
    bbox_area,
    detected,
    aligned
):
    kp_linear = 1.0
    max_linear_velocity = 0.1
    desired_area_ratio = 0.15

    # TODO 1:
    # Return 0.0 if target is absent or not aligned
    if not detected or not aligned:
        return 0.0

    # TODO 2:
    # Call calculate_area_ratio()
    A_ratio = calculate_area_ratio(image_width,image_height,bbox_area)

    # TODO 3:
    # Return 0.0 if area ratio is None
    if A_ratio is None:
        return 0.0

    # TODO 4:
    # Calculate area error
    area_error = desired_area_ratio - A_ratio

    # TODO 5:
    # Return 0.0 if area error is zero or negative
    if area_error <= 0:
        return 0.0

    # TODO 6:
    # Calculate proportional linear velocity
    linear_velocity = kp_linear * area_error

    # TODO 7:
    # Apply maximum velocity saturation
    if linear_velocity >= max_linear_velocity:
        return max_linear_velocity
    

    return linear_velocity


if __name__ == "__main__":

    # Existing print test cases
    print(calculate_area_ratio(640, 480, 10000))
    print(calculate_area_ratio(1280, 960, 40000))
    print(calculate_area_ratio(640, 480, 26035))
    print(calculate_area_ratio(640, 480, 0))
    print(calculate_area_ratio(0, 480, 10000))
    print(calculate_area_ratio(640, 480, 400000))
    print(calculate_area_ratio(640, 480, float("nan")))
    print("------------------------------------------------------")
    print(calculate_linear_velocity(640, 480, 6144, True, True))
    print(calculate_linear_velocity(640, 480, 30720, True, True))
    print(calculate_linear_velocity(640, 480, 46080, True, True))
    print(calculate_linear_velocity(640, 480, 61440, True, True))
    print(calculate_linear_velocity(640, 480, 10000, True, False))
    print(calculate_linear_velocity(640, 480, 0, False, False))
    print(calculate_linear_velocity(640, 480, 400000, True, True))