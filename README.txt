Face, Eye, and Smile Detection using OpenCV
==========================================

Description:
------------
This project uses OpenCV's Haar Cascade Classifiers to detect faces, eyes, and smiles in real-time using your system's webcam.

Files Required:
---------------
1. haarcascade_frontalface_default.xml
2. haarcascade_eye.xml
3. haarcascade_smile.xml

(Place these files in the `./model/` folder.)

Installation:
-------------
1. Make sure Python 3.x is installed.
2. Install the required dependencies:
   pip install -r requirements.txt

Usage:
------
1. Run the script:
   python main.py

2. The webcam will open and start detecting:
   - Face
   - Eye (open/closed)
   - Smile (smiling/not smiling)

3. Press 'q' to quit the program.

Output:
-------
- Green rectangle around the face.
- "Eye opened" / "Eye closed" above the face depending on detection.
- "Smiling" / "Not Smiling" above the face depending on detection.
- "Face Detected" tag when a face is detected.

Notes:
------
- You must have a webcam for real-time detection.
- Haar cascade XML files should be correctly placed in the `model` directory.
