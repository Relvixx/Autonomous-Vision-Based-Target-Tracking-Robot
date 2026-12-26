import sys
from pathlib import Path

import cv2
import numpy as np


# Detection configuration
LOWER_GREEN = np.array([45, 80, 40], dtype=np.uint8)
UPPER_GREEN = np.array([85, 255, 255], dtype=np.uint8)

KERNEL = np.ones((3, 3), dtype=np.uint8)
MIN_CONTOUR_AREA = 500.0


def create_clean_mask(image):
    """Convert a BGR image into a cleaned binary mask."""

    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    mask = cv2.inRange(hsv_image, LOWER_GREEN, UPPER_GREEN)

    opened_mask = cv2.morphologyEx(
        mask, cv2.MORPH_OPEN, KERNEL
    )

    cleaned_mask = cv2.morphologyEx(
        opened_mask, cv2.MORPH_CLOSE, KERNEL
    )

    return cleaned_mask


def detect_target(image, debug_img=None):
    """Detect the largest valid green target in a BGR image."""

    height, width = image.shape[:2]

    # Default result when no valid target is detected
    result = {
        "detected": False,
        "center_x": 0.0,
        "center_y": 0.0,
        "bbox_area": 0.0,
        "image_width": width,
        "image_height": height
    }

    # Create cleaned binary mask
    cleaned_mask = create_clean_mask(image)

    # Find external contours
    contours, _ = cv2.findContours(
        cleaned_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Return default result if no contours exist
    if not contours:
        return result

    # Select the largest contour
    largest_contour = max(contours, key=cv2.contourArea)

    contour_area = cv2.contourArea(largest_contour)

    # Reject contours below the minimum area
    if contour_area < MIN_CONTOUR_AREA:
        return result

    # Calculate image moments
    moments = cv2.moments(largest_contour)

    # Prevent division by zero
    if moments["m00"] == 0:
        return result

    # Calculate target centroid
    center_x = moments["m10"] / moments["m00"]
    center_y = moments["m01"] / moments["m00"]

    # Calculate bounding box
    x, y, w, h = cv2.boundingRect(largest_contour)

    bbox_area = float(w * h)

    # Update detection result
    result["detected"] = True
    result["center_x"] = center_x
    result["center_y"] = center_y
    result["bbox_area"] = bbox_area

    # Optional debug visualization
    if debug_img is not None:

        # Red contour
        cv2.drawContours(
            debug_img,
            [largest_contour],
            0,
            (0, 0, 255),
            3
        )

        # Yellow bounding box
        point1 = (x, y)
        point2 = (x + w - 1, y + h - 1)

        cv2.rectangle(
            debug_img,
            point1,
            point2,
            (0, 255, 255),
            3
        )

        # Blue centroid
        center = (
            int(round(center_x)),
            int(round(center_y))
        )

        cv2.circle(
            debug_img,
            center,
            8,
            (255, 0, 0),
            -1
        )

    return result


def main():

    # Default test image path
    image_path = (
        Path(__file__).resolve().parent
        / "test_images"
        / "Green target on gray background.png"
    )

    # Optional image path supplied through terminal
    if len(sys.argv) > 1:
        image_path = Path(sys.argv[1])

    # Load image
    image = cv2.imread(str(image_path))

    if image is None:
        print(f"Image loading failed: {image_path}")
        return

    print("Image loaded successfully")

    # Preserve original image
    debug_img = image.copy()

    # Perform target detection
    result = detect_target(image, debug_img)

    # Display detection status
    if result["detected"]:
        print("\nTarget detected")
    else:
        print("\nNo target detected")

    # Display standardized result
    print("\n--- Target Information ---")

    for key, value in result.items():
        print(f"{key}: {value}")
        
    #Save Experimental Evidence
    output_dir = Path(__file__).resolve().parent / "results"
    output_dir.mkdir(exist_ok=True)
    mask_path = output_dir / f"{image_path.stem}_mask.png"
    debug_path = output_dir / f"{image_path.stem}_debug.png"
    clean_mask = create_clean_mask(image)

    mask_saved = cv2.imwrite(str(mask_path), clean_mask)
    debug_saved = cv2.imwrite(str(debug_path), debug_img)

    print(f"Mask saved: {mask_saved} -> {mask_path.name}")
    print(f"Debug saved: {debug_saved} -> {debug_path.name}")


    # Display images
    cv2.imshow("Original Image", image)
    cv2.imshow("Debug Image", debug_img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()