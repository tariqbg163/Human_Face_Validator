import cv2
import numpy as np

from utils.constants import *

from utils.image_utils import (
    brightness_score,
    blur_score
)

def check_lighting(image):

    score = brightness_score(image)

    return (
        MIN_BRIGHTNESS
        <= score
        <= MAX_BRIGHTNESS
    )

def check_blur(image):

    score = blur_score(image)

    return score > BLUR_THRESHOLD

def check_plain_background(image):

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    variance = gray.var()

    return variance < 50000