# t_shading.py
import numpy as np
import cv2
from vector_interp import vector_interp

def t_shading(img, vertices, uv, textImg):
    """
    Texture shading: xrisimopoiei texture map kai uv sintetagmenes gia to trigono.
    
    - img: eikona (M x N x 3)
    - vertices: 3 x 2 pinakas me (x, y) sintetagmenes
    - uv: 3 x 2 pinakas me (u, v) kanonikopoihmenes sintetagmenes
    - textImg: eikona texture (K x L x 3) me times sto [0, 1]
    """
    if img is None:
        raise ValueError("H eisodos img einai None. Sigoyrepsoy oti arxikopoieitai sosta.")

    img_copy = img.copy()
    H, W, _ = img.shape
    textH, textW, _ = textImg.shape

    # Oria sarosewn
    ymin = max(min(vertices[:, 1]), 0)
    ymax = min(max(vertices[:, 1]), H - 1)

    v0, v1, v2 = vertices
    uv0, uv1, uv2 = uv

    for y in range(int(ymin), int(ymax) + 1):
        scan_points = []
        uv_points = []

        for (p1, p2, uv1_, uv2_) in [(v0, v1, uv0, uv1), (v1, v2, uv1, uv2), (v2, v0, uv2, uv0)]:
            if (p1[1] <= y <= p2[1]) or (p2[1] <= y <= p1[1]):
                x = vector_interp(p1, p2, p1, p2, y, dim=2)[0]
                uv_interp = vector_interp(p1, p2, uv1_, uv2_, y, dim=2)
                scan_points.append(x)
                uv_points.append(uv_interp)

        if len(scan_points) == 2:
            x_start, x_end = sorted(scan_points)
            uv_start, uv_end = uv_points if scan_points[0] <= scan_points[1] else uv_points[::-1]

            for x in range(int(x_start), int(x_end) + 1):
                if 0 <= x < W:
                    uv_now = vector_interp([x_start], [x_end], uv_start, uv_end, x, dim=1)
                    tx = min(max(int(uv_now[0] * textW), 0), textW - 1)
                    ty = min(max(int(uv_now[1] * textH), 0), textH - 1)
                    img_copy[y, x] = textImg[ty, tx]  # Xwris /255.0 – to texture einai idi normal

    return img_copy
