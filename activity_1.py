import cv2
import matplotlib.pyplot as plt
import numpy as np


def apply_color_filter(image,filter_type):
    filtered_image = image.copy()
    if filter_type == "red_tint":
        filtered_image[:,:,1] = 0 # Green Channel, set to 0
        filtered_image[:,:,0] = 0 # Blue Channel, set to 0
    elif filter_type == "green_tint":
        filtered_image[:,:,2] = 0 # Red Channel, set to 0
        filtered_image[:,:,0] = 0 # Blue Channel, set to 0
    elif filter_type == "blue_tint":
        filtered_image[:,:,2] = 0 # Red Channel, set to 0
        filtered_image[:,:,1] = 0 # Green Channel, set to 0
    return filtered_image




image = cv2.imread("/Users/atharva.gautam.29/Desktop/AI Python/OpenCV/Lesson 5/watercolor.jpg")
if image is None:
    print("Error: Image not found")
else:
    filter_type = "original"
    print("Enter the following keys to apply a filter:")
    print("'r' - Red tint")
    print("'g' - Green tint")
    print("'b' - Blue tint")
    print("'i' - Increase the intensity of red")
    print("'d' - Decreasing the intensity of blue")
    print("'q' - Quit")
    while True:
        filtered_image = apply_color_filter(image,filter_type)
        cv2.imshow("Filtered Image",filtered_image)
        key = cv2.waitKey(0) & 0xFF
        if key == ord("r"):
            filter_type = "red_tint"
        elif key == ord("g"):
            filter_type = "green_tint"
        elif key == ord("b"):
            filter_type = "blue_tint"
        elif key == ord("i"):
            filter_type = "increase"
        elif key == ord("d"):
            filter_type = "decrease"
        elif key == ord("q"):
            print("Exiting...")
            break
        else:
            print("Invalid Key, please use the keys as mentioned above.")
cv2.destroyAllWindows()



