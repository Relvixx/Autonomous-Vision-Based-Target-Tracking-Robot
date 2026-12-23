import cv2
import numpy as np
img_path = "/home/relvixx/Autonomous Vision-Based Target Tracking/experiments/m2/test_images/Green target on gray background.png"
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
    
    test_mask = mask.copy()
    test_mask[20,20] = 255
    test_mask[center_y_hsv,center_x_hsv] = 0
    
    opened_mask = cv2.morphologyEx(test_mask, cv2.MORPH_OPEN, kernel)
    closed_mask = cv2.morphologyEx(opened_mask, cv2.MORPH_CLOSE, kernel)
    
    print("--- Before Cleaning ---")
    print(f"White noise [20,20]: {test_mask[20, 20]}")
    print(f"Black hole center: {test_mask[center_y_hsv, center_x_hsv]}")

    print("--- After Opening ---")
    print(f"White noise [20,20]: {opened_mask[20, 20]}")
    print(f"Target after opening: {opened_mask[center_y_hsv, center_x_hsv]}")

    print("--- After Closing ---")
    print(f"White noise [20,20]: {closed_mask[20, 20]}")
    print(f"Black hole center: {closed_mask[center_y_hsv, center_x_hsv]}")
    print(f"Target after closing: {closed_mask[center_y_hsv, center_x_hsv]}")
    
    #cv2.imshow("My Image", img)
    #cv2.imshow("My HSV_Image", img_hsv)
    #cv2.imshow("My MASK Image", mask)
    #cv2.imshow("Noisy Mask", noisy_mask)
    #cv2.imshow("Erosion", erode_mask)
    #cv2.imshow("opened mask", opened_mask)
    """cv2.imshow("Hole Mask", hole_mask)
    cv2.imshow("dilation Mask", dilate_mask)
    cv2.imshow("closed Mask", closed_mask)"""
    cv2.imshow("Test Image", test_mask)
    cv2.imshow("opened Mask", opened_mask)
    cv2.imshow("closed Mask", closed_mask)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()