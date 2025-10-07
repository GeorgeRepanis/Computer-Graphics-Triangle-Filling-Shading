# Computer-Graphics-Triangle-Filling-Shading

 Short description

Vectorized triangle rasterization in Python (NumPy/OpenCV) with flat shading and UV texture mapping. Core routines interpolate attributes, handle depth ordering, and render a 512×512 image. Demo scripts produce flat-shaded and texture-mapped outputs; code is clean and well-commented.  

Requirements

* Python 3.x
* Packages: `numpy`, `opencv-python` (uses `pickle` via `np.load(..., allow_pickle=True)` for `hw1.npy`). 

Files

 `hw1.npy` — contains `v_pos2d`, `t_pos_idx`, `v_uvs`, `depth`. `fresque-saint-georges-2452226686.jpg` — texture image for UV mapping. 

Installation

pip install numpy opencv-python


How to run

Flat shading
python demo_f.py
Generates `output_flat.jpg`. 


python demo_g.py

Generates `output_texture.jpg`. 

Notes

* Rendering uses depth ordering (z-buffer style) at 512×512 resolution.  
* Implementation is fully vectorized (no Python loops) for speed. 

