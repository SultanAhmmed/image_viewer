# Image Viewer using OpenCV

## Overview

A simple Python OpenCV project that allows users to:

* Load an image from a file path
* Display the image
* Save a copy of the image

This project is designed for beginners learning OpenCV fundamentals.

---

## Features

* Read images using OpenCV
* Display images in a window
* Save images to disk
* Simple command-line menu
* Basic error handling for invalid image paths

---

## Requirements

* Python 3.x
* OpenCV

Install OpenCV:

```bash
pip install opencv-python
```
or
```bash
uv init
uv add opencv-python
```

## How to Run

Run the program:

```bash
python main.py
```
or 

```bash
uv run main.py
```

---

## Menu

```text
1. View Image
2. Exit
```

### View Image

1. Select option 1.
2. Enter the image path.
3. The image will be displayed.
4. Choose whether to save a copy of the image.

### Exit

Select option 2 to close the application.

---

## Example

```text
--------------------------------------------------
1. View Image
2. Exit
--------------------------------------------------
Choose option: 1

Enter image path: sample.jpg

Do you want to save a copy? (y/n): y

Image saved successfully!
```

---

## Concepts Learned

This project demonstrates:

* `cv2.imread()`
* `cv2.imshow()`
* `cv2.waitKey()`
* `cv2.destroyAllWindows()`
* `cv2.imwrite()`
* Functions
* User input handling
* Basic error handling

---

## Future Improvements

* Image resize
* Image crop
* Grayscale conversion
* Blur effects
* Edge detection
* Support for multiple image formats
* GUI interface using Tkinter or PyQt

---

## Author

Sultan Ahmmed

Learning OpenCV and Computer Vision.
