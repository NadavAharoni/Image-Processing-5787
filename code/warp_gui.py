# A small window with sliders for exercise 18. It calls YOUR functions warp_image_loop and warp_image from ex18.py.
# You do not need to change this file, except for one line: after you create ex18.py (in the same folder),
# remove the "#" from the line "# import ex18" below. Until then the window works, and shows OpenCV's result.
# Run:
#   python warp_gui.py <image_file>
import base64
import importlib
import os
import sys
import time
import tkinter as tk
import traceback
from tkinter import filedialog

import cv2
import numpy as np

ex18 = None
# import ex18                                   # <-- remove the "#" when ex18.py exists (your functions warp_image_loop and warp_image)

# DEFAULT_IMAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images", "ocean_300_400.jpg")
MAX_WIDTH, MAX_HEIGHT = 520, 420              # the image is shrunk for display if it is larger


def reference_warp(img, angle_deg, scale_x, scale_y, shift_x, shift_y, interpolation):
    """The same transformation made with cv2.warpAffine, to compare with your result."""
    h, w = img.shape[:2]
    cx, cy = (w - 1) / 2, (h - 1) / 2
    t = np.deg2rad(angle_deg)
    to_origin = np.array([[1, 0, -cx], [0, 1, -cy], [0, 0, 1]])
    scale = np.array([[scale_x, 0, 0], [0, scale_y, 0], [0, 0, 1]])
    rotate = np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
    back = np.array([[1, 0, cx + shift_x], [0, 1, cy + shift_y], [0, 0, 1]])
    M = back @ rotate @ scale @ to_origin
    flag = cv2.INTER_NEAREST if interpolation == "nearest" else cv2.INTER_LINEAR
    return cv2.warpAffine(img, M[:2], (w, h), flags=flag)


class WarpApp:
    def __init__(self, root, image):
        self.root = root
        root.title("Exercise 18: warp_image")
        self.original = image                  # the BGR image, as read by cv2.imread

        top = tk.Frame(root)
        top.pack(side=tk.TOP, fill=tk.X)
        tk.Button(top, text="Open image", command=self.open_image).pack(side=tk.LEFT, padx=4, pady=4)
        tk.Button(top, text="Reload ex18.py", command=self.reload_code).pack(side=tk.LEFT, padx=4)
        tk.Button(top, text="Reset sliders", command=self.reset).pack(side=tk.LEFT, padx=4)

        self.interp = tk.StringVar(value="nearest")
        for name in ("nearest", "bilinear"):
            tk.Radiobutton(top, text=name, variable=self.interp, value=name,
                           command=self.update).pack(side=tk.LEFT, padx=4)
        tk.Label(top, text="  Show:").pack(side=tk.LEFT)
        self.source = tk.StringVar(value="warp_image" if ex18 else "OpenCV")
        for name in ("warp_image", "warp_image_loop", "OpenCV"):
            tk.Radiobutton(top, text=name, variable=self.source, value=name,
                           command=self.update).pack(side=tk.LEFT, padx=2)

        self.canvas = tk.Canvas(root, bg="gray", width=MAX_WIDTH, height=MAX_HEIGHT)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.status = tk.Label(root, anchor="w", justify="left", fg="#222")
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

        sliders = tk.Frame(root)
        sliders.pack(side=tk.BOTTOM, fill=tk.X)
        self.angle = self.add_slider(sliders, "Rotation (degrees)", -180, 180, 1, 0)
        self.sx = self.add_slider(sliders, "Scale X", 0.2, 3.0, 0.01, 1.0)
        self.sy = self.add_slider(sliders, "Scale Y", 0.2, 3.0, 0.01, 1.0)
        self.tx = self.add_slider(sliders, "Shift X (pixels)", -300, 300, 1, 0)
        self.ty = self.add_slider(sliders, "Shift Y (pixels)", -300, 300, 1, 0)
        self.update()

    def add_slider(self, parent, label, low, high, step, start):
        s = tk.Scale(parent, from_=low, to=high, resolution=step, orient=tk.HORIZONTAL,
                     label=label, command=lambda _: self.update())
        s.set(start)
        s.pack(fill=tk.X)
        return s

    def open_image(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")])
        img = cv2.imread(path) if path else None
        if img is not None:
            self.original = img
            self.update()

    def reload_code(self):
        """Re-read ex18.py after you edited it, without closing the window."""
        if ex18 is None:
            self.status.config(text='Remove the "#" from the line "# import ex18" in warp_gui.py, then run it again', fg="red")
            return
        try:
            importlib.reload(ex18)
        except Exception:
            traceback.print_exc()
            self.status.config(text="Could not reload ex18.py - see the terminal", fg="red")
            return
        self.update()

    def reset(self):
        for slider, value in ((self.angle, 0), (self.sx, 1.0), (self.sy, 1.0), (self.tx, 0), (self.ty, 0)):
            slider.set(value)

    def update(self):
        if not hasattr(self, "ty"):            # the sliders are still being created
            return
        args = (self.original, self.angle.get(), self.sx.get(), self.sy.get(),
                self.tx.get(), self.ty.get(), self.interp.get())
        who = self.source.get()
        if who != "OpenCV" and ex18 is None:
            self.status.config(text='Remove the "#" from the line "# import ex18" in warp_gui.py, then run it again', fg="red")
            return
        try:
            start = time.perf_counter()
            if who == "OpenCV":
                out = reference_warp(*args)
            elif who == "warp_image_loop":
                out = ex18.warp_image_loop(*args)
            else:
                out = ex18.warp_image(*args)
            ms = (time.perf_counter() - start) * 1000
        except Exception:
            traceback.print_exc()
            self.status.config(text=f"{self.source.get()} raised an error - see the terminal", fg="red")
            return
        problem = self.check(out)
        if problem:
            self.status.config(text=problem, fg="red")
            return
        self.status.config(text=f"{who}: {ms:.1f} ms", fg="#222")
        self.show(out)

    def check(self, out):
        if not isinstance(out, np.ndarray):
            return f"{self.source.get()} must return a NumPy array"
        if out.shape != self.original.shape:
            return f"The result has shape {out.shape}, expected {self.original.shape}"
        if out.dtype != np.uint8:
            return f"The result has dtype {out.dtype}, expected uint8"
        return None

    def show(self, img_bgr):
        h, w = img_bgr.shape[:2]
        k = min(MAX_WIDTH / w, MAX_HEIGHT / h, 1.0)
        if k < 1.0:
            img_bgr = cv2.resize(img_bgr, (int(w * k), int(h * k)), interpolation=cv2.INTER_AREA)
        ok, png = cv2.imencode(".png", img_bgr)
        self.photo = tk.PhotoImage(data=base64.b64encode(png.tobytes()))   # kept, so it is not garbage collected
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor="nw", image=self.photo)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <image_file>")
        exit(1)

    filename = sys.argv[1] 
    img = cv2.imread(filename)
    if img is None:
        print(f"failed to read image from {filename}")
        sys.exit(1)
    root = tk.Tk()
    WarpApp(root, img)
    root.mainloop()
