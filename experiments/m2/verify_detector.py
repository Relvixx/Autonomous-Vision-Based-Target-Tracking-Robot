import cv2
from target_detector import detect_target

image = cv2.imread(
    "experiments/m2/test_images/Green target on gray background.png"
)

assert image is not None

result = detect_target(image)

assert result["detected"] is True

print("PASS: Valid target detection")

# Test 2: No-target detection

image = cv2.imread(
    "experiments/m2/test_images/target_absent.png"
)

assert image is not None

result = detect_target(image)

assert result["detected"] is False
assert result["center_x"] == 0.0
assert result["center_y"] == 0.0
assert result["bbox_area"] == 0.0

print("PASS: No-target detection")

# Test 3: Small contour rejection
image = cv2.imread(
    "experiments/m2/test_images/small_green_target.png"
)
assert image is not None
result = detect_target(image)

assert result["detected"] is False
assert result["center_x"] == 0.0
assert result["center_y"] == 0.0
assert result["bbox_area"] == 0.0

print("PASS: Small contour rejection")

# Test 4: Target recovery
# Absent ke baad wapas valid target do, detector recover hona chahiye
image = cv2.imread(
    "experiments/m2/test_images/Green target on gray background.png"
)
assert image is not None
result = detect_target(image)

assert result["detected"] is True
assert result["center_x"] > 0
assert result["center_y"] > 0
assert result["bbox_area"] > 0

print("PASS: Target recovery")

print("\nAll 4 tests passed!")