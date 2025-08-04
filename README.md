# Facial-recognition-mini-proj
This Python application utilizes the power of OpenCV to perform real-time face and eye detection through a system webcam. It is designed to continuously monitor a live video stream and detect human faces and eyes using Haar Cascade classifiers, a classic machine learning-based approach for object detection. If no face is detected in the video frame, the system triggers an audible beep alert to notify the user. This alert feature currently works on Windows only, using the winsound module to generate a short beep.

The application serves as a lightweight attention or presence monitoring system. As long as a face is detected, the program overlays bounding boxes on the video feed to visually indicate detection. It also performs eye detection within the detected facial region and provides a simple accuracy score based on how many eyes are visible in the frame. Specifically:

2 eyes detected → Accuracy: 95%

1 eye detected → Accuracy: 75%

No eyes → Accuracy: 50%

This scoring is displayed directly on the video stream, providing real-time feedback about detection confidence. If no face is detected at all, a beep will play to alert the user. This is useful in scenarios like monitoring focus during study or work sessions, checking alertness in driver monitoring systems, or verifying presence in online exam environments.

The application is written entirely in Python and is easy to run and modify. It relies solely on standard modules and OpenCV, requiring no external complex installations or machine learning models. The program is a great starting point for beginners in computer vision who want to explore real-time video analysis and basic alert systems.

For demonstration purposes, a GIF or screen recording (demo.gif) can be included to show the interface and functionality. The code is modular and can be extended to support cross-platform audio alerts, logging of detection data, or replacement of Haar Cascades with more advanced deep learning models for better accuracy.
