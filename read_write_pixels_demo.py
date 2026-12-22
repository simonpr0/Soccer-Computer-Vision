import cv2 as cv
import os
import matplotlib.pyplot as plt

def readAndWriteSinglePixel():
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages', 'screenshot_spread_soccer.png')
    img = cv.imread(imgPath)
    imgRGB = cv.cvtColor(img, cv.COLOR_BGR2RGB)

    plt.figure()
    plt.imshow(imgRGB)
    plt.show()

    grass_pixel = imgRGB[600, 1028] # selecting a pixel
    imgRGB[600, 1028] = (255, 0, 0) # changing color of a pixel

    plt.figure()
    plt.imshow(imgRGB)
    plt.show()

    debug = 1

def readAndWritePixelRegion():
    root = os.getcwd()
    imgPath = os.path.join(root, 'demoImages', 'screenshot_spread_soccer.png')
    img = cv.imread(imgPath)
    imgRGB = cv.cvtColor(img, cv.COLOR_BGR2RGB)


    scoreboardRegion = imgRGB[153:253, 594:980]

    h, w = scoreboardRegion.shape[:2]

    startX = 238
    startY = 100

    imgRGB[startY:startY + h, startX: startX + w] = scoreboardRegion  # copying scoreboard

    plt.figure()
    plt.imshow(imgRGB)
    plt.show()

    debug = 1

if __name__ == '__main__':
    # readAndWriteSinglePixel()
    readAndWritePixelRegion()