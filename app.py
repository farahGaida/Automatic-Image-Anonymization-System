from flask import Flask, render_template, request
import cv2
import os

import config

from services.detect_windshield import detect_windshield
from services.detect_person import detect_person
from services.filter_boxes import filter_persons
from services.blur import blur_boxes

from utils.padding import add_padding

app = Flask(__name__)

os.makedirs(config.UPLOAD_FOLDER, exist_ok=True)
os.makedirs(config.RESULT_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        file = request.files["image"]

        path = os.path.join(config.UPLOAD_FOLDER, file.filename)

        file.save(path)

        image = cv2.imread(path)

        # detection
        windshield_boxes = detect_windshield(path)
        person_boxes = detect_person(path)

        # filter persons inside windshield
        person_boxes = filter_persons(person_boxes, windshield_boxes)

        # padding
        windshield_boxes = [
            add_padding(b, image.shape, config.PADDING)
            for b in windshield_boxes
        ]

        person_boxes = [
            add_padding(b, image.shape, config.PADDING)
            for b in person_boxes
        ]

        # blur
        image = blur_boxes(image, windshield_boxes)
        image = blur_boxes(image, person_boxes)

        result_path = os.path.join(config.RESULT_FOLDER, file.filename)

        cv2.imwrite(result_path, image)

        return render_template("result.html", image=file.filename)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)