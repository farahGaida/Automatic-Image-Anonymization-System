import cv2

def blur_boxes(image, boxes):

    for box in boxes:

        x1, y1, x2, y2 = map(int, box)

        roi = image[y1:y2, x1:x2]

        blurred = cv2.GaussianBlur(roi, (51,51), 0)

        image[y1:y2, x1:x2] = blurred

    return image