from PIL import Image
import numpy as np

IMG = Image.open(r"/workspaces/pixel/sunset.jpg")

pixel_array = np.array(IMG)

pixel_array = pixel_array.astype(object)


for i in range(len(pixel_array)):
    for j in range(len(pixel_array[i])):
        pixel = pixel_array[i][j]
        rgb_value = "rgb(" + str(pixel[0]) + ", " + str(pixel[1]) + ", " + str(pixel[2]) + ")"
    pixel_array[i][j] = rgb_value

print("PAINTING = [" + str(pixel_array) + "]")
