import cv2
import numpy as np
from sklearn.cluster import KMeans
from matplotlib.colors import rgb2hex
from flask import Flask, render_template, request, redirect, url_for
import os
from datetime import datetime
def extract_colors(image_path, num_colors=10, max_size=400):
    """Extracts the dominant colors from an image using KMeans clustering"""
    image = cv2.imread(image_path)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = image.reshape((-1, 3))  # flatten
    kmeans = KMeans(n_clusters=num_colors, random_state=42)
    kmeans.fit(image)
    colors = kmeans.cluster_centers_.astype(int)

    hex_colors = [rgb2hex(color/255) for color in colors]
    # print(hex_colors)
    return hex_colors


app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Ensure the upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.context_processor
def insert_year():
    return{'current_year': datetime.now().year}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_image():
    """Upload images"""
    if 'image' not in request.files:
        return 'No file part'
    file = request.files['image']
    if file.filename == '':
        return 'No selected file'
    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        return redirect(url_for('analyze_image', filename=file.filename))

    return 'Something went wrong'


@app.route('/analyze/<filename>')
def analyze_image(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    colors = extract_colors(filepath)
    return render_template('palette.html', filename=filename, colors=colors)

if __name__ == '__main__':
    app.run(debug=True)

