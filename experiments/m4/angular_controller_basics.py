import math
ANGULAR_DEADBAND = 0.05

def calculate_angular_velocity(image_width, center_x, detected):
    kp = 0.5
    max_angular_velocity = 0.3
    deadband = ANGULAR_DEADBAND

    if not detected:
        return 0.0

    elif not math.isfinite(image_width):
        return 0.0

    elif image_width <= 0:
        return 0.0

    elif not math.isfinite(center_x):
        return 0.0

    elif center_x < 0 or center_x >= image_width:
        return 0.0


    # TODO 1: Calculate image center
    img_center = image_width/2

    # TODO 2: Calculate pixel error
    e_pixel = img_center - center_x

    # TODO 3: Calculate normalized error
    e_norm = e_pixel / img_center
    
    # TODO: Check whether error is inside the deadband
    # If yes, return 0.0
    
    if abs(e_norm) <= deadband:
        return 0.0

    # TODO 4: Calculate angular velocity
    angular_velocity = kp*e_norm
    
    # TODO: Limit positive angular velocity
    if angular_velocity >= max_angular_velocity:
        angular_velocity = max_angular_velocity
    
    # TODO: Limit negative angular velocity
    elif angular_velocity <= -max_angular_velocity:
            angular_velocity = -max_angular_velocity


    return angular_velocity


if __name__ == "__main__":

    # Existing print test cases
    # Valid observations
    print(calculate_angular_velocity(640, 160, True))
    print(calculate_angular_velocity(640, 320, True))
    print(calculate_angular_velocity(640, 480, True))
    print(calculate_angular_velocity(640, 0, False))
    print("--------------------------------------------")
    # Invalid observations
    print(calculate_angular_velocity(0, 100, True))
    print(calculate_angular_velocity(-640, 100, True))
    print(calculate_angular_velocity(640, -10, True))
    print(calculate_angular_velocity(640, 640, True))
    print(calculate_angular_velocity(640, 900, True))
    print(calculate_angular_velocity(640, float("nan"), True))
    print(calculate_angular_velocity(640, float("inf"), True))
    print("--------------------------------------------")
    print(calculate_angular_velocity(640, 0, True))
    print(calculate_angular_velocity(640, 80, True))
    print(calculate_angular_velocity(640, 560, True))
    print(calculate_angular_velocity(640, 639, True))
    print("--------------------------------------------")
    print(calculate_angular_velocity(640, 310, True))
    print(calculate_angular_velocity(640, 330, True))
    print(calculate_angular_velocity(640, 304, True))
    print(calculate_angular_velocity(640, 336, True))
    print(calculate_angular_velocity(640, 303, True))
    print(calculate_angular_velocity(640, 337, True))