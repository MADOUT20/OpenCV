# OpenCV Color Detection and Tracking

[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)

<p align="center">
  <a href="https://opencv.org/">
    <img src="https://opencv.org/wp-content/uploads/2020/07/OpenCV_logo_no_text.png" alt="OpenCV logo" width="140">
  </a>
</p>

## Overview

This project uses OpenCV and Python to detect and track colored objects through a live webcam feed. The application converts each camera frame from BGR to HSV, creates a mask for configured color ranges, identifies large contours, and draws persistent tracking points on the output image.

The project demonstrates a practical computer-vision workflow including:

- Live webcam capture
- BGR to HSV color conversion
- HSV threshold masks
- Contour detection and area filtering
- Object position calculation
- Real-time canvas drawing

<p align="center">
  <img src="./assets/color-tracking-flow.svg" alt="Color detection pipeline" width="850">
</p>

## Detectable Colors

| Color | Tracking ID | Display Color |
|:---:|:---:|:---:|
| Orange | 0 | Orange |
| Magenta | 1 | Magenta |
| Green | 2 | Green |
| Blue | 3 | Blue |

<p align="center">
  <img src="./assets/tracking-palette.svg" alt="Tracked color palette" width="700">
</p>

## How It Works

1. The webcam frame is captured and copied for display.
2. The frame is converted to the HSV color space.
3. `cv2.inRange()` creates a binary mask for every configured color.
4. External contours are found with `cv2.findContours()`.
5. Small regions are ignored when their contour area is below `500` pixels.
6. Each detected object's center is stored and drawn onto the result frame.

## Quick Start

```bash
# Clone the repository
git clone https://github.com/MADOUT20/OpenCV.git
cd OpenCV

# Install dependencies
pip install opencv-python numpy

# Run the project
python PROJECTS/COLOR_DETECTION_AND_TRACKING.py
```

Press `Q` to close the live OpenCV window.

## Project Structure

```text
OpenCV/
|-- PROJECTS/
|   `-- COLOR_DETECTION_AND_TRACKING.py
|-- assets/
|   |-- color-tracking-flow.svg
|   `-- tracking-palette.svg
`-- ReadMe.md
```

## Technologies

<div align="center">

[![OpenCV Docs](https://img.shields.io/badge/OpenCV-Documentation-5C3EE8?style=flat-square)](https://docs.opencv.org/)
[![Python](https://img.shields.io/badge/Python-Language-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Arrays-013243?style=flat-square&logo=numpy&logoColor=white)](https://numpy.org/)
[![Tutorials](https://img.shields.io/badge/OpenCV-Tutorials-1A73E8?style=flat-square)](https://docs.opencv.org/4.x/d9/df8/tutorial_root.html)

</div>

## OpenCV Resources

- [OpenCV Official Website](https://opencv.org/)
- [OpenCV Python Documentation](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)
- [Image and Video I/O](https://docs.opencv.org/4.x/d0/da7/tutorial_table_of_content_core.html)
- [Image Processing Tutorials](https://docs.opencv.org/4.x/d2/d96/tutorial_py_table_of_contents_imgproc.html)

## Requirements

- Python 3.10 or newer
- A working webcam
- OpenCV
- NumPy

## Author

**Siddharth Chillapwar**

<p align="center">
  <sub>Built with OpenCV and Python for real-time computer vision exploration.</sub>
</p>
