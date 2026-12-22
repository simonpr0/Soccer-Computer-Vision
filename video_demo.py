import numpy as np
import cv2 as cv
import os

def videoFromFile():
    root = os.getcwd()
    vidPath = os.path.join(root, 'demoVideo', 'demo_video.mp4')
    cap = cv.VideoCapture(vidPath)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        cv.imshow('video', frame)
        delay = int(1000/60)
        if cv.waitKey(delay)== ord('q'):
            break

def writeVideoToFile():
    root = os.getcwd()
    vidPath = os.path.join(root, 'demoVideo', 'demo_video.mp4')
    cap = cv.VideoCapture(vidPath)
    fourcc = cv.VideoWriter_fourcc(*'mp4v')
    outPath = os.path.join(root, 'demoVideo', 'output_demo_video.mp4')

    fps = cap.get(cv.CAP_PROP_FPS)
    width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
    out = cv.VideoWriter(outPath, fourcc, fps, (width, height))
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        out.write(frame)
        cv.imshow('output_demo_video', frame)

        if cv.waitKey(1) == ord('q'):
            break
    
    cap.release()
    out.release()
    cv.destroyAllWindows()

if __name__ == '__main__':
    writeVideoToFile()