import numpy as np
import cv2
from render_img import render_img

# Fwrtosh dedomenwn
data = np.load("hw1.npy", allow_pickle=True).item()

vertices = data["v_pos2d"]
faces = data["t_pos_idx"]
vcolors = data["v_uvs"]  # UV coords gia texture
depth = data["depth"]

# Fortosi texture eikonas
texture = cv2.imread("fresque-saint-georges-2452226686.jpg")
if texture is None:
    raise FileNotFoundError("Η εικόνα fresque-saint-georges-2452226686.jpg δεν βρέθηκε!")

texture = cv2.cvtColor(texture, cv2.COLOR_BGR2RGB) / 255.0
texture = np.flipud(texture)

# Rendering me texture
img = render_img(faces, vertices, vcolors, depth, shading='g', texture=texture)

# Apothikeysi
cv2.imwrite("output_texture.jpg", (img[:, :, ::-1] * 255).astype(np.uint8))
print("✅ Αποθηκεύτηκε: output_texture.jpg")
