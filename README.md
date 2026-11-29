# Computer Vision Applications with OpenCV
### Process the Data, Code the Future

A hands-on collection of computer vision projects built with **Python** and **OpenCV**. The repository goes from image processing fundamentals to real-world applications such as object detection, tracking, and live video analysis.

Computer vision sits behind autonomous vehicles, smart city systems, security cameras, and drones. This repo is my way of learning how those systems work by building them step by step.

---

## Table of Contents

- [Topics and Projects](#topics-and-projects)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Verify Your Setup](#verify-your-setup)
- [Project Structure](#project-structure)
- [Roadmap](#roadmap)
- [License](#license)

---

## Topics and Projects

1. **Python and Image Processing Fundamentals**
2. **Image, Video, and Camera Analysis**
3. **AI Applications**
4. **Advanced Image Processing**
5. **UAV-Based Ship Tracking**
6. **Live Traffic Analysis with YOLOv8**
7. **Lane Density Analysis with ROI**

Every topic is developed through live coding, with the goal of designing and delivering computer vision projects end to end.

## Tech Stack

| Tool | Purpose |
|---|---|
| Python | Main programming language |
| OpenCV (`opencv-python`, `opencv-contrib-python`) | Image and video processing |
| NumPy | Array and matrix operations |
| Matplotlib | Visualization |
| Pillow | Image I/O |
| scikit-image | Additional image processing algorithms |
| ipykernel | Jupyter notebook support |
| VS Code | Code editor |
| Git & GitHub | Version control |

---

## Getting Started

### 1. Prerequisites

- [Python 3.9+](https://www.python.org/downloads/)
- [VS Code](https://code.visualstudio.com/) with the Python extension
- [uv](https://docs.astral.sh/uv/) (fast Python package and environment manager)
- [Git](https://git-scm.com/)

### 2. Clone the Repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 3. Create a Virtual Environment

```bash
uv venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
uv pip install numpy matplotlib pillow opencv-python opencv-contrib-python scikit-image ipykernel
```

Or with pip:

```bash
python -m pip install numpy matplotlib pillow opencv-python opencv-contrib-python scikit-image ipykernel
```

> **Windows note:** If the installation fails with a security error, check whether **Smart App Control** is turned on in Windows Security (App & browser control). Turning it off and restarting VS Code resolves this.

---

## Verify Your Setup

Run the script below. If you see the version info in the terminal and a window with a green circle, your environment is ready.

```python
import sys
import cv2
import numpy as np
import matplotlib
import PIL

print("=" * 60)
print("COMPUTER VISION ENVIRONMENT READY!")
print("=" * 60)

print("Python     :", sys.version.split()[0])
print("OpenCV     :", cv2.__version__)
print("NumPy      :", np.__version__)
print("Matplotlib :", matplotlib.__version__)
print("Pillow     :", PIL.__version__)

# 300x400 px RGB canvas
img = np.zeros((300, 400, 3), dtype=np.uint8)
cv2.circle(img, (200, 150), 60, (0, 255, 0), -1)  # green circle
cv2.putText(img, "OpenCV Test", (110, 260),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

cv2.imshow("OpenCV Setup Test", img)
print("\nPress any key while the window is focused to close it...")
cv2.waitKey(0)
cv2.destroyAllWindows()
```

---

## Project Structure

```
.
├── data/              # Sample images and videos
├── notebooks/         # Jupyter notebooks
├── src/               # Python scripts for each topic
├── .gitignore
├── LICENSE
└── README.md
```

> Adjust this section to match your actual folder layout.

## Roadmap

- [ ] Image processing fundamentals
- [ ] Video and webcam analysis
- [ ] Object detection with YOLOv8
- [ ] Live traffic analysis
- [ ] Lane density analysis with ROI
- [ ] UAV-based ship tracking

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

**Author:** `<your-name>` · [GitHub](https://github.com/<your-username>)
