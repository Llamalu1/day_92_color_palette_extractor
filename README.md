# 🎨 Color Palette Extractor 🎨

A simple **Flask + Python** web app that allows users to upload an image and automatically extract the **10 most dominant colors** as a clean color palette.

The app uses **OpenCV**, **NumPy**, and **scikit-learn** for image processing and clustering (KMeans), then displays the palette with hover-to-view HEX codes.

---

## 🚀 Features

- 🖼 Upload an image (JPG, PNG, etc.)
- 🎨 Extract 10 dominant colors using **K-Means clustering**
- 🌈 Display image and palette side-by-side
- 🧾 Hover to view HEX color values
- ✂️ Select and copy HEX codes manually
- 🥾 Clean responsive UI built with **Bootstrap**

---

## 🧠 Tech Stack

- **Python 3.x**
- **Flask** – web framework
- **NumPy** – numerical operations
- **OpenCV** – image processing
- **scikit-learn** – KMeans clustering
- **Matplotlib** – for RGB to HEX conversion
- **Bootstrap 5** – frontend styling

---
##  🖼️ Screenshot
![screenshot1.png](static%2Fimages%2Fscreenshot1.png)
![screenshot2.png](static%2Fimages%2Fscreenshot2.png)
## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Llamalu1/day_92_color_palette_extractor.git
cd day_92_color_palette_extractor
