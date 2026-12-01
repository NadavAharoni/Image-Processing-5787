import sys
import cv2
import numpy as np

if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <string>")
    exit(1)

filename = sys.argv[1]

img = cv2.imread(filename)
if img is None:
    print(f"failed to read {filename}")
    exit(1)

img_list = []
img_list.append((img[10, 20], "img[10, 20]"))
img_list.append((img[:, :, 0], "img[:, :, 0]"))
img_list.append((img[100:200, 50:150], "img[100:200, 50:150]"))
img_list.append((img[::2, ::2], "img[::2, ::2]"))
img_list.append((img[::-1, :], "img[::-1, :]"))
img_list.append((img[:, ::-1, :], "img[:, ::-1, :]"))
img_list.append((img[0], "img[0]"))
img_list.append((img[:, 0], "img[:, 0]"))

for img_slice, description in img_list:
    print(f"{description}: shape: {img_slice.shape}, dtype: {img_slice.dtype}")
    print(f"stride: {img_slice.strides}")

