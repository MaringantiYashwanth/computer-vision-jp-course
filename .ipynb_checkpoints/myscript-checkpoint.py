import cv2
import numpy as np


###########
##FUNCTION#####

###################
# Showing images with opencv
#####################

img = np.zeros(shape=(512, 512, 3), dtype=np.int8)
while true:
    cv2.imshow('my_drawing', img)
    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()