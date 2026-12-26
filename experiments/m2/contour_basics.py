import cv2
import numpy as np
img_path = "/home/relvixx/Autonomous Vision-Based Target Tracking/experiments/m2/test_images/small_green_target.png"
img = cv2.imread(img_path)


if img is None:
    print("Image not found")
else:
    print("Image loaded successfully")
    
    #BGR
    """height, width, channels = img.shape
    print(f"Height: {height}\nWidth: {width}\nchannels: {channels}")
    
    
    center_x = width // 2
    center_y = height // 2
    print(f"Image center: ({center_x}, {center_y})")
    
    
    top_left_pixel = img[0,0]
    print(f"Top-Left-Pixel: {top_left_pixel}")
    
    
    center_pixel = img[center_y, center_x]
    print(f"Center pixel: {center_pixel}")
    """
    ######################################################################################################
    #HSV
    ##################################################################################################
    
    img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    height_hsv, width_hsv, channels_hsv = img_hsv.shape
    print(f"Height: {height_hsv}\nWidth: {width_hsv}\nchannels: {channels_hsv}")
    
    center_x_hsv = width_hsv // 2
    center_y_hsv = height_hsv // 2
    print(f"Image center: ({center_x_hsv}, {center_y_hsv})")
        
        
    top_left_pixel_hsv = img_hsv[0,0]
    print(f"Top-Left-Pixel: {top_left_pixel_hsv}")
        
        
    center_pixel_hsv = img_hsv[center_y_hsv, center_x_hsv]
    print(f"Center pixel: {center_pixel_hsv}")
    
    ###################################################################################################
    #mask
    ##################################################################################
    
    lower_bound = np.array([45, 80, 40], dtype=np.uint8)
    upper_bound = np.array([85, 255, 255], dtype = np.uint8)
    
    mask = cv2.inRange(img_hsv, lower_bound, upper_bound)
    
    print(f"Mask Image Shape : {mask.shape}")
    
    print(f"Top-Left Pixel : {mask[0,0]}")
    
    print(f"Center Pixel : {mask[center_y_hsv,center_x_hsv]}")
    
    ######################################################################################
    #mask-copy for opening
    #######################################################################################
        
    """noisy_mask = mask.copy()
    noisy_mask[20, 20] = 255
        
    kernel = np.ones((3,3), dtype=np.uint8)
    
    erode_mask = cv2.erode(noisy_mask, kernel, iterations=1)
    opened_mask = cv2.dilate(erode_mask, kernel, iterations=1)
    
    print(f"Before Opening : {noisy_mask[20,20]}")
    print(f"After Opening : {opened_mask[20,20]}")
    print(f"Center Pixel : {noisy_mask[center_y_hsv,center_x_hsv]}")"""
    
    ######################################################################################
    #mask-copy for closing
    #######################################################################################
    """hole_mask = mask.copy()
    hole_mask[center_y_hsv, center_x_hsv] = 0
    
    dilate_mask = cv2.dilate(hole_mask, kernel, iterations=1)
    closed_mask = cv2.erode(dilate_mask, kernel, iterations=1)
    
    print(f"Before Opening : {hole_mask[center_y_hsv, center_x_hsv]}")
    print(f"After Opening : {closed_mask[center_y_hsv, center_x_hsv]}")
    print(f"Center Pixel : {hole_mask[center_y_hsv,center_x_hsv]}")"""
    
    ######################################################################################
    #morphological short
    #################################################################################
    
    kernel = np.ones((3,3), dtype=np.uint8)
    
    """test_mask = mask.copy()
    test_mask[20,20] = 255
    test_mask[center_y_hsv,center_x_hsv] = 0"""
    
    opened_mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    closed_mask = cv2.morphologyEx(opened_mask, cv2.MORPH_CLOSE, kernel)
    
    """print("--- Before Cleaning ---")
    print(f"White noise [20,20]: {test_mask[20, 20]}")
    print(f"Black hole center: {test_mask[center_y_hsv, center_x_hsv]}")

    print("--- After Opening ---")
    print(f"White noise [20,20]: {opened_mask[20, 20]}")
    print(f"Target after opening: {opened_mask[center_y_hsv, center_x_hsv]}")

    print("--- After Closing ---")
    print(f"White noise [20,20]: {closed_mask[20, 20]}")
    print(f"Black hole center: {closed_mask[center_y_hsv, center_x_hsv]}")
    print(f"Target after closing: {closed_mask[center_y_hsv, center_x_hsv]}")"""
    
    ################################################################################
    #find counter
    ################################################################################
    
    contours, hierarchy = cv2.findContours(
    closed_mask,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
    )
    
    total_contours = len(contours)
    print(f"Total contours: {total_contours}")
    debug_img = img.copy()
    cv2.drawContours(debug_img, contours, -1, (0, 0, 255), 3)
    if total_contours:
        print(f"Shape of first contour is : {contours[0].shape}")
        print(f"starting 5 boundary of first contour is: {contours[0][:5]}")
        largest_contour = max(contours, key=cv2.contourArea)
        area = cv2.contourArea(largest_contour)
        min_contour_area = 500.0
        if area < min_contour_area:
            print("No target detected: Contour too small")
        else:
            print("accepted target")
            print(f"Area is : {area}")
            M = cv2.moments(largest_contour)
            if M["m00"] == 0:
                print("m00 is zero")
            else:
                center_x = M["m10"] / M["m00"]
                center_y = M["m01"] / M["m00"]
                print(f"center_x : {center_x}")
                print(f"center_y : {center_y}")
                x, y, w, h = cv2.boundingRect(largest_contour)
                bbox_area = w * h
                print(f"Value of bounding box : {x},{y},{w},{h}")
                print(f"Area of Bounding box:{bbox_area}")
                point1 = (x, y)
                point2 = (x + w - 1, y + h - 1)
                cv2.rectangle(debug_img, point1, point2, (0,255,255), 3)
                center = (int(round(center_x)), int(round(center_y)))
                cv2.circle(debug_img, center, 8, (255,0,0), -1)
                
    else:
        print("No target detected")
        
    ####################################################################################
    #draw counter
    ####################################################################################
    
    



    cv2.imshow("Original Image", img)
    cv2.imshow("Debug Image", debug_img)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()