import sys
import cv2

if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <string>")
    exit(1)

filename = sys.argv[1]

img = cv2.imread(filename)
if img is None:
    print(f"failed to read {filename}")
    exit(1)

r = img[:, :, 2]
g = img[:, :, 1]
b = img[:, :, 0]

print(f"r: max: {r.max()}, min: {r.min()}, mean: {r.mean()}")
print(f"g: max: {g.max()}, min: {g.min()}, mean: {g.mean()}")
print(f"b: max: {b.max()}, min: {b.min()}, mean: {b.mean()}")

print(img[10, 20])

img2 = img.ravel()
print(f"img: shape: {img.shape}, dtype: {img.dtype}")
print(f"img2: shape: {img2.shape}, dtype: {img2.dtype}")
