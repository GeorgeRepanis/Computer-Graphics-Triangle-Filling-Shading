# full_texture_demo.py
# Πλήρης demo που απεικονίζει τρίγωνα με texture mapping πάνω στην εικόνα του Αγίου Γεωργίου

import numpy as np
import cv2
import os


def vector_interp(p1, p2, V1, V2, coord, dim):
    if p1[dim - 1] == p2[dim - 1]:
        return V1
    t = (coord - p1[dim - 1]) / (p2[dim - 1] - p1[dim - 1])
    return (1 - t) * V1 + t * V2


def t_shading(img, vertices, uv, textImg):
    img_copy = img.copy()
    H, W, _ = img.shape
    textH, textW, _ = textImg.shape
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
                    tx = min(int(uv_now[0] * textW), textW - 1)
                    ty = min(int(uv_now[1] * textH), textH - 1)
                    img_copy[y, x] = textImg[ty, tx] / 255.0
    return img_copy


if __name__ == "__main__":
    # Load texture image (Saint George)
    texture_path = "fresque-saint-georges-2452226686.jpg"
    if not os.path.exists(texture_path):
        raise FileNotFoundError("Η εικόνα του Αγίου Γεωργίου δεν βρέθηκε.")

    texture = cv2.imread(texture_path)
    texture = cv2.resize(texture, (512, 512))

    # Δημιουργούμε καμβά
    canvas = np.ones((512, 512, 3), dtype=np.float32)

    # Ορίζουμε τρίγωνα με συντεταγμένες και UV (σε 0–1 κανονικοποιημένο χώρο)
    triangles = [
        {
            "vertices": np.array([[100, 100], [200, 120], [150, 250]]),
            "uv": np.array([[0.2, 0.2], [0.4, 0.2], [0.3, 0.6]])
        },
        {
            "vertices": np.array([[250, 200], [300, 280], [200, 350]]),
            "uv": np.array([[0.5, 0.4], [0.6, 0.6], [0.4, 0.7]])
        },
        {
            "vertices": np.array([[350, 100], [400, 150], [300, 200]]),
            "uv": np.array([[0.7, 0.2], [0.8, 0.3], [0.6, 0.4]])
        }
    ]

    # Εφαρμόζουμε texture σε κάθε τρίγωνο
    for tri in triangles:
        canvas = t_shading(canvas, tri['vertices'], tri['uv'], texture)

    # Αποθήκευση τελικής εικόνας
    output_path = "saint_george_textured.png"
    cv2.imwrite(output_path, (canvas * 255).astype(np.uint8))
    print(f"Η τελική εικόνα αποθηκεύτηκε στο: {output_path}")
