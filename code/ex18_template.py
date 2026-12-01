# Exercise 18: copy this file to ex18.py (in the same folder as warp_gui.py) and fill in the two functions.
# Then remove the "#" from the line "# import ex18" in warp_gui.py, and run: python warp_gui.py <image_file>
import numpy as np


def warp_image_loop(img, angle_deg, scale_x, scale_y, shift_x, shift_y, interpolation):
    """
    The same as warp_image below, but with Python loops: one output pixel at a time, nearest neighbor.
    It is enough to support interpolation == "nearest" (ignore the argument).
    """
    h, w = img.shape[:2]
    # TODO: build the matrix M and its inverse (or copy them from warp_image), then loop over the output pixels.
    return img.copy()     # for now: no change


def warp_image(img, angle_deg, scale_x, scale_y, shift_x, shift_y, interpolation):
    """
    Return the image after: scaling around its center, then rotating around its center,
    then shifting by (shift_x, shift_y) pixels. Use backward mapping.

    img           : (h, w, 3) uint8 array (BGR)
    angle_deg     : rotation angle in degrees (positive = as in exercise 15)
    scale_x/y     : scale factors (2.0 = twice as large)
    shift_x/y     : shift in pixels (positive x = right, positive y = down)
    interpolation : "nearest" or "bilinear"

    Returns an array with the same shape and dtype (uint8) as img. Pixels that come from outside img are black.
    """
    h, w = img.shape[:2]

    # TODO 1: build the 3x3 matrix M (source -> output):
    #         center to the origin, scale, rotate, then back to the center plus the shift.
    # TODO 2: M_inv = np.linalg.inv(M)
    # TODO 3: for every output pixel, compute its source position (sx, sy), without loops (np.indices).
    # TODO 4: "nearest": round sx, sy.  "bilinear": blend the 4 neighbors.
    # TODO 5: output pixels whose source is outside the image stay black.

    return img.copy()     # for now: no change
