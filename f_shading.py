import numpy as np
import cv2

def f_shading(img, vertices, vcolors):
    """
    Efarmozei flat shading se trigwno me bash tis korifes kai ta chromata.
    An ta xrwmata einai 2D (uv), ginetai metatropi se RGB.
    """

    updated_img = img.copy()

    # Bebaiwsou oti ta vcolors einai (3 x 3) — an oxi, simplirose
    if vcolors.shape[1] == 2:
        # Prosthetoume ena trito kanali 
        vcolors = np.hstack([vcolors, np.zeros((3, 1), dtype=vcolors.dtype)])

    # Ypologismos mesou orou xrwmatos (RGB)
    mean_color = np.mean(vcolors, axis=0)

    # Bebaiwsou oti einai typou float kai me swsta oria
    mean_color = np.clip(mean_color, 0, 1)  # Periorismos metaksi [0, 1]

    # Metatropi apo RGB → BGR + 0–255 uint8
    bgr_color = (mean_color[::-1] * 255).astype(np.uint8)

    # Teliki metatropi se tuple
    bgr_color = tuple(int(c) for c in bgr_color)

    # Ktaskevi trigvnou
    pts = np.array(vertices, dtype=np.int32).reshape((-1, 1, 2))

    # Zwgrafise to trigwno
    cv2.fillPoly(updated_img, [pts], color=bgr_color)

    return updated_img
