# Number Plate Recognition
Reads text from vehicle photos using Python, OpenCV and EasyOCR.
A simple rebuild, inspired by my internship work. It is not the original NRTC code.

## Run
    pip install -r requirements.txt
    python anpr.py car.jpg

The output is saved as `result.jpg`.

## Limitation
It reads all text in the image. Plate detection is not added yet.
