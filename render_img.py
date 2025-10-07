# render_img.py
import numpy as np
from f_shading import f_shading
from t_shading import t_shading

def render_img(faces, vertices, vcolors, depth, shading, texture=None):
    """
    Dimiourgei eikona 512x512 apo tis plirofories tou montelou.

    faces: (K x 3) pinakas me deiktes korifwn ana trigwno
    vertices: (L x 2) 2D sintetagmenes kathe korifis
    vcolors: (L x 3) xrwmata RGB gia flat h UV syntetagmenes gia texture shading
    depth: (L x 1) bathos kathe korifis
    shading: 'f' ή 'g'
    texture: eikona (an shading == 'g')
    """

    H, W = 512, 512
    img = np.ones((H, W, 3), dtype=np.float32)

    # meso bathos gia kathe trigwno
    face_depths = np.array([
        np.mean(depth[face]) for face in faces
    ])

    sorted_faces = np.argsort(-face_depths)  #pio makrina prwta

    for i in sorted_faces:
        tri_idx = faces[i]
        tri_vertices = vertices[tri_idx]
        tri_colors = vcolors[tri_idx]  # eite RGB eite UV

        if shading == "f":
            img = f_shading(img, tri_vertices, tri_colors)

        elif shading == "g":
            if texture is None:
                raise ValueError("Texture απαιτείται για Gouraud shading.")
            img = t_shading(img, tri_vertices, tri_colors, texture)

        else:
            raise ValueError(f"Άγνωστο shading mode: {shading}")

    return img
