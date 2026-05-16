from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
import json
import os
import uuid
from werkzeug.utils import secure_filename
from tensorflow.keras.preprocessing import image

# -------------------- Flask App --------------------
app = Flask(__name__)

# -------------------- Upload Folder --------------------
UPLOAD_FOLDER = "static"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# -------------------- Load Model --------------------
model = tf.keras.models.load_model("plant_disease_model.h5")

# -------------------- Load Class Labels --------------------
with open("class_indices.json") as f:
    class_indices = json.load(f)

labels = [label.strip() for label in class_indices.keys()]

# -------------------- Treatment Dictionary --------------------
from treatments import TREATMENT   # or paste TREATMENT directly here

# -------------------- Routes --------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["image"]

        if file.filename == "":
            return render_template("index.html", error="No file selected")

        # Save image
        filename = secure_filename(file.filename)
        unique_name = f"{uuid.uuid4()}_{filename}"
        file_path = os.path.join(UPLOAD_FOLDER, unique_name)
        file.save(file_path)

        # Preprocess image
        img = image.load_img(file_path, target_size=(224, 224))
        img = image.img_to_array(img) / 255.0
        img = np.expand_dims(img, axis=0)

        # Prediction
        prediction = model.predict(img)
        class_id = np.argmax(prediction)
        confidence = round(float(np.max(prediction)) * 100, 2)

        disease = labels[class_id].strip()

        result = TREATMENT.get(
            disease,
            {
                "status": "Unknown",
                "treatment": "No treatment information available."
            }
        )

        return render_template(
            "index.html",
            image_path=file_path,
            disease=disease,
            status=result["status"],
            treatment=result["treatment"],
            confidence=confidence
        )

    return render_template("index.html")


# -------------------- Run App --------------------
if __name__ == "__main__":
    app.run(debug=True)
