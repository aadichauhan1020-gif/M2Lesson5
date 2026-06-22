import cv2
import numpy as np

def filter(image, filter_type):
    filtered_image = image.copy()
    if filter_type == 'red tint':
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 1] = 0
    elif filter_type == 'green tint':
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 2] = 0
    elif filter_type == 'blue tint':
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 2] = 0
    elif filter_type == 'increase red':
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], 50)
    elif filter_type == 'decrease blue':
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], 50)
    return filtered_image
image_path = 'Image.jpg'
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found.")
else:
    filter_type = 'original'

    print("press the following to select a filter: ")
    print("1. Red Tint")
    print("2. Green Tint")
    print("3. Blue Tint")
    print("4. Increase Red")
    print("5. Decrease Blue")
    print("Press 'q' to quit.")

    while True:
        filtered_image = filter(image, filter_type)
        cv2.imshow('Filtered Image', filtered_image)
        key = cv2.waitKey(0) & 0xFF
        if key == ord('1'):
            filter_type = 'red tint'
        elif key == ord('2'):
            filter_type = 'green tint'
        elif key == ord('3'):
            filter_type = 'blue tint'
        elif key == ord('4'):
            filter_type = 'increase red'
        elif key == ord('5'):
            filter_type = 'decrease blue'
        elif key == ord('q'):
            break
        else:
            print("Invalid input. Please select a valid filter or press 'q' to quit.")
        
cv2.destroyAllWindows()