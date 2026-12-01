# Shown in class on December 1, 2026, to explain a NumPy optimization of the warp:
# instead of a loop over the output pixels, build arrays of ALL the pixel indices (np.indices),
# stack them into one (3, h*w) matrix of homogeneous coordinates, and multiply it by the inverse matrix once,
# which gives the source position of every output pixel at the same time.
# See the slide "A vectorized warp" in the slides (image-processing-slides).

import sys
import cv2
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as plt_patches

if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <image_file>")
    exit(1)

print(f"Image file: {sys.argv[1]}")
img = cv2.imread(sys.argv[1])
if img is None:
    print("failed to read the image")
    exit(1)

print(f"Image shape: {img.shape}")
h, w = img.shape[:2]
ys, xs = np.indices((h, w))                  # y, x of every output pixel

print(f"ys shape: {ys.shape}, dtype: {ys.dtype}")
print(f"xs shape: {xs.shape}, dtype: {xs.dtype}")

print(ys[0:5, 0:5])
print(xs[0:5, 0:5])
coords = np.stack([xs.ravel(), ys.ravel(), np.ones(h * w)])   # (3, h*w)

print(f"coords shape: {coords.shape}, dtype: {coords.dtype}")
print(coords[:, 640:650])

# create a translation matrix by (1.5, 0.2)
M = np.array([[1, 0, 1.5],
              [0, 1, 0.2],
              [0, 0, 1]])   # translation transform matrix

warped_coords = np.linalg.inv(M) @ coords        # all pixels in one product
print(warped_coords[:, 640:650])

sx, sy, _ = warped_coords
c = np.round(sx).astype(int).reshape(h, w)
r = np.round(sy).astype(int).reshape(h, w)

inside = (r >= 0) & (r < h) & (c >= 0) & (c < w)
out = np.zeros_like(img)
out[inside] = img[r[inside], c[inside]] 
