import numpy as np
import cv2
from render_img import render_img

# Fortwsi dedomenwn apo hw1.npy
data = np.load("hw1.npy", allow_pickle=True).item()

# Antistoixisi metablitwn apo to dict
vertices = data["v_pos2d"]
faces = data["t_pos_idx"]
vcolors = data["v_uvs"]     
depth = data["depth"]

# Ektelesh Flat shading
img = render_img(faces, vertices, vcolors, depth, shading='f')

# Apothikeysi
cv2.imwrite("output_flat.jpg", (img * 255).astype(np.uint8))
print("✅ Αποθηκεύτηκε: output_flat.jpg")
