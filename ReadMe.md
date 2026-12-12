# OpenCV Computer Vision Projects

[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)

<p align="center">
  <a href="https://opencv.org/">
    <img src="https://opencv.org/wp-content/uploads/2020/07/OpenCV_logo_no_text.png" alt="OpenCV logo" width="140">
  </a>
</p>

A collection of hands-on computer-vision projects built with Python and OpenCV. Each script is in the repository root so it is easy to find and run.

## Projects

### 1. Color Detection and Tracking

Detects configured colors in a live camera feed using HSV thresholding, finds object contours, and draws colored tracking marks on the frame.

- Converts each frame from BGR to HSV.
- Filters orange, magenta, green, and blue color ranges.
- Finds object centers and draws tracking points.

<p align="center">
  <img src="./assets/color-tracking-flow.svg" alt="Color tracking flow: webcam, HSV conversion, color mask, contours, and tracking marks" width="850">
</p>

<p align="center">
  <img src="./assets/tracking-palette.svg" alt="Orange, magenta, green, and blue tracking colors" width="700">
</p>

Run:

```bash
python COLOR_DETECTION_AND_TRACKING.py
```

Press `Q` to close the window.

### 2. Document Scanner

Finds the largest four-corner page-like contour in the camera image and transforms it into a flattened, top-down scan.

- Uses grayscale conversion, blur, Canny edges, dilation, and erosion.
- Selects the largest contour with four corners.
- Applies a perspective transform to produce a 540 × 640 scan.
- Uses the default webcam (camera index `0`).

<p align="center">
  <img src="./assets/document-scanner-flow.svg" alt="Document scanner flow: camera image, edge detection, page contour, and perspective-corrected scan" width="850">
</p>

Run:

```bash
python DOCUMENT_SCANNER.PY
```

Press `Q` to close the scanner.

### 3. Number Plate Detection

Uses OpenCV's Russian number-plate Haar cascade to detect plates in video frames, highlight detections, and show a cropped region of interest.

- Uses `Resources/haarcascade_russian_plate_number.xml` if present; otherwise uses the cascade bundled with OpenCV.
- Uses `Resources/video12.mp4` when present; otherwise opens the default webcam.
- Press `S` to save the most recently detected plate crop to `Resources/Scanned/`.

<p align="center">
  <img src="./assets/number-plate-detection-flow.svg" alt="Number plate detection flow: video or webcam, grayscale frame, Haar cascade, plate crop, and saved image" width="850">
</p>

Run:

```bash
python NUMBER_PLATE_DETECTION.py
```

## Quick Start

```bash
git clone https://github.com/MADOUT20/OpenCV.git
cd OpenCV
python -m pip install opencv-python numpy
```

Run any of the three commands above from the repository root. The webcam-based projects need camera access. The number-plate detector can use the optional video and cascade files in `Resources/`.

## Repository Layout

```text
OpenCV/
|-- COLOR_DETECTION_AND_TRACKING.py
|-- DOCUMENT_SCANNER.PY
|-- NUMBER_PLATE_DETECTION.py
|-- ReadMe.md
`-- assets/
    |-- color-tracking-flow.svg
    |-- document-scanner-flow.svg
    |-- number-plate-detection-flow.svg
    `-- tracking-palette.svg
```

## Learn More

[![OpenCV Website](https://img.shields.io/badge/OpenCV-Official%20Website-5C3EE8?style=flat-square&logo=opencv&logoColor=white)](https://opencv.org/)
[![OpenCV Docs](https://img.shields.io/badge/OpenCV-Documentation-1A73E8?style=flat-square)](https://docs.opencv.org/4.x/)
[![Python](https://img.shields.io/badge/Python-Official%20Site-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Official%20Site-013243?style=flat-square&logo=numpy&logoColor=white)](https://numpy.org/)

## Author

**Siddharth Chillapwar**
