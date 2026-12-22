import cv2 as cv
import os 
import matplotlib.pyplot as plt
import numpy as np

def pureColors():
    zeros = np.zeros((100, 100))
    ones = np.ones((100, 100))

    bImg = cv.merge((zeros, 255*ones, zeros))
    blackImg = cv.merge((zeros, zeros, zeros))

    plt.figure()
    plt.subplot(231)
    plt.imshow(bImg)
    plt.title("blue")
    plt.subplot(232)
    plt.imshow(blackImg)
    plt.title("black")
    plt.show()

def bgrChannelGrayscale():
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages', 'screenshot_spread_soccer.png')
    img = cv.imread(imgPath)
    b, g, r = cv.split(img)

    zeros = np.zeros_like(b)

    plt.figure()
    plt.subplot(131)
    plt.imshow(b, cmap='gray')
    plt.title("b channel")

    plt.show()


def bgrChannelColor():
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages', 'screenshot_spread_soccer.png')
    img = cv.imread(imgPath)
    b, g, r = cv.split(img)

    zeros = np.zeros_like(b)

    bImage = cv.merge((b, zeros, zeros))
    gImage = cv.merge((zeros, g, zeros))
    rImage = cv.merge((zeros, zeros, r))

    plt.figure()
    plt.subplot(131)
    plt.imshow(bImage)
    plt.title("b channel")
    plt.subplot(132)
    plt.imshow(gImage)
    plt.title("g channel")
    plt.subplot(133)
    plt.imshow(rImage)
    plt.title("r channel")

    plt.show()

if __name__ == '__main__':
    # pureColors()
    # bgrChannelGrayscale()
    bgrChannelColor()