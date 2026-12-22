import cv2 as cv
import os
import numpy as np

def readImage():
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages', 'screenshot_spread_soccer.png')  # get file path for image
    img = cv.imread(imgPath)    # read the image
    debug = 1
    cv.imshow('img', img)
    cv.waitKey(0)

def writeImage():
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages', 'screenshot_spread_soccer.png')  # get file path for image
    img = cv.imread(imgPath)    # read the image
    outPath = imgPath = os.path.join(root, 'demoImages', 'output_screenshot_spread_soccer.png')
    cv.imwrite(outPath, img)

if __name__ == '__main__':
    writeImage()