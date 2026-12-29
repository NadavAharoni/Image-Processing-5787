---
title: "Digital Image Processing"
subtitle: "96533.1.1 — Michlala Jerusalem College, 2026–2027"
author: "Nadav Aharoni"
date: now                      # render time, shown in the footer
date-format: "YYYY-MM-DD HH:mm"
lang: en
dir: ltr
format:
  revealjs:
    embed-resources: false   # GitHub Pages: small HTML + a libraries folder that rarely changes
    slide-number: true
    footer: "Digital Image Processing · updated {{< meta date >}}"
    css: slides.css
    code-line-numbers: false
    highlight-style: github
    include-after-body: zoom.html   # click a figure to zoom
    include-in-header:
      text: |
        <!-- MathJax 2: no "fast preview" copy of each formula (it was sometimes left on the slide, so a kernel showed twice) -->
        <script type="text/x-mathjax-config">
          MathJax.Hub.Config({"fast-preview": {disabled: true}, menuSettings: {CHTMLpreview: false}});
        </script>
---

# Introduction

## The human eye

![](media/intro_eye_he.svg){height=470 fig-align="center"}

[Source: Rhcastilhos, translated by benherz and Jmarchn, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Schematic_diagram_of_the_human_eye_he.svg), CC BY-SA 3.0]{.small}

## The retina

![](media/intro_retina.svg){height=520 fig-align="center"}

[Source: Bfazek, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Schematic_diagram_of_the_eye_and_retina.svg), CC BY-SA 4.0]{.small}

## Sensitivity to color

![](media/intro_cone_response.svg){width=80%}

[Source: Maxim Razin, DrBob and Zeimusu (after Bowmaker and Dartnall, 1980), [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cone-response-en.svg), CC BY-SA 3.0]{.small}

## RGB color model

:::: {.columns}
::: {.column width="35%"}
![](media/intro_rgb_venn.svg){width=100%}
:::
::: {.column width="65%"}
![](media/intro_lcd_subpixels.jpg){width=100%}
:::
::::

[Sources: Immanuelle, [Venn diagram rgb](https://commons.wikimedia.org/wiki/File:Venn_diagram_rgb.svg), CC BY-SA 4.0; Daniel Schwen, [LCD Pixels Macro](https://commons.wikimedia.org/wiki/File:LCD_Pixels_Macro.jpg), CC BY-SA 2.5 (both Wikimedia Commons)]{.small}

## RGB vs CMYK

:::: {.columns}
::: {.column width="50%"}
![](media/intro_rgb_venn.svg){width=100%}
:::
::: {.column width="50%"}
![](media/intro_subtractive.svg){width=100%}
:::
::::

[Sources: Immanuelle, [Venn diagram rgb](https://commons.wikimedia.org/wiki/File:Venn_diagram_rgb.svg), CC BY-SA 4.0; SharkD and others, [SubtractiveColor](https://commons.wikimedia.org/wiki/File:SubtractiveColor.svg), public domain (both Wikimedia Commons)]{.small}

## CMYK: four inks

![](media/intro_cmyk_separations.jpg){width=100%}

[Source: Magica, [Subtractive color synthesis CMYK](https://commons.wikimedia.org/wiki/File:Subtractive_color_synthesis_CMYK.jpg), Wikimedia Commons, CC BY-SA 4.0]{.small}

# Images in memory

## An image as a 3D array

![](media/rgb_planes.svg){width=100%}

## An image is an array of numbers

![](media/image_array.svg){width=100%}

## In memory: one block of bytes

![](media/image_memory.svg){width=100%}

## Three planes: a logical view

![](media/rgb_planes_logical.svg){width=100%}

## One channel is a view

![](media/channel_view.svg){width=100%}

## OpenCV: B, G, R

![](media/bgr_order.svg){width=85%}

- `cv2.imread` gives **B, G, R**: `img[:, :, 0]` is the **blue** channel.
- Matplotlib expects R, G, B: `cv2.cvtColor(img, cv2.COLOR_BGR2RGB)`.
- Why? History: OpenCV started at Intel in 1999, when B, G, R was common
  in cameras and in Windows bitmaps (BMP files store B, G, R). It stayed for compatibility.

## Three planes, or one

- Color image: `shape == (H, W, 3)` — rows, columns, channels.
- Grayscale image: `shape == (H, W)` — one plane.
- Rows first: `img[row, col]` — that is `img[y, x]`, **not** `img[x, y]`.
- Size: 1920 × 1080 × 3 = 6,220,800 bytes ≈ 6 MB (before compression).
- JPEG/PNG files are compressed; in memory the image is the full array.

## A byte

- 8 bits → 2^8^ = 256 values → `0 .. 255`.
- `00000000` = 0, `11111111` = 255.
- 0 = no light (black), 255 = full intensity.
- What is 255 + 1 in one byte?

. . .

`11111111 + 1 = 1 00000000` → the 9th bit does not fit → **0**

# NumPy

## Why not Python lists?

![](media/list_vs_array.svg){width=100%}

## Why not Python loops?

Brighten a 300 × 400 color image (360,000 values):

| | time |
|---|---|
| Python loop | ~100 ms |
| NumPy | ~1 ms |

- About 100× faster. A 12-megapixel photo with a loop: **~10 seconds**.
- NumPy runs the loop in compiled C code, over one block of memory of one type.
- See `code/loop_vs_numpy.py`.

## Every array has a type: `dtype`

```python
import numpy as np

a = np.array([[10, 100, 200],
              [50, 150, 250]], dtype=np.uint8)
```

| dtype | bytes | range |
|---|---|---|
| `np.uint8` | 1 | 0 .. 255 |
| `np.int16` | 2 | −32,768 .. 32,767 |
| `np.int32` | 4 | about ±2.1 billion |
| `np.float32` | 4 | ~7 significant digits |
| `np.float64` | 8 | ~16 significant digits |

Images are almost always `uint8`.

## Array attributes

```python
a.dtype      # uint8
a.shape      # (2, 3)  -> (rows, columns)
a.ndim       # 2       -> number of dimensions
a.size       # 6       -> number of elements
a.itemsize   # 1       -> bytes per element
a.nbytes     # 6       -> size * itemsize
a[1, 2]      # 250     -> row 1, column 2
```

For a color image: `shape == (H, W, 3)`, `ndim == 3`.

## Creating arrays

```python
np.zeros((3, 4), dtype=np.uint8)            # all 0
np.ones((3, 4), dtype=np.float32)           # all 1.0
np.full((3, 4), 7, dtype=np.uint8)          # all 7
np.arange(12)                               # 0, 1, ..., 11
np.arange(12).reshape(3, 4)                 # same values, shape (3, 4)
np.zeros((480, 640, 3), dtype=np.uint8)     # a black color image
```

## Operations are elementwise

```python
a + 10        # adds 10 to every element
a * 2         # multiplies every element
a + a         # element by element
a.min(), a.max(), a.mean(), a.sum()
a.max(axis=0) # max of each column
a.max(axis=1) # max of each row
```

No loops: one expression works on the whole array.

## `max(axis=...)`: the axis you name disappears

![](media/axis_2d.svg){width=100%}

- The axis you give is the one that is **collapsed**: all values along it become one value.
- `axis=0` runs down the rows → one result per column. `axis=1` runs along a row → one result per row.
- The same for `min`, `sum`, `mean`, ...

## A 3D array: `axis=1`

![](media/axis_3d_box.svg){width=100%}

- Shape `(3, 4, 2)` without axis 1 → `(3, 2)`. Rule: remove the named axis from the shape.

## `axis=1`, with numbers

![](media/axis_3d_numbers.svg){width=100%}

Each depth slice `a[:, :, d]` is a 2D plane — like a color channel `img[:, :, c]`.

## Images: `axis` can be a tuple

For an image `img` with shape `(H, W, 3)`:

```python
img.max(axis=2)          # (H, W): the brightest channel of each pixel
img.mean(axis=(0, 1))    # (3,):   the mean of each channel (B, G, R)
img.max(axis=(0, 1))     # (3,):   the max of each channel
img.max()                # one number: the max of everything
```

- `axis=(0, 1)` collapses rows **and** columns: all H × W values of a channel become one number.
- The result has one value per channel: shape `(3,)`, a 1D array of 3 values.
- `img.max(axis=(0, 1))` gives the same as `img.max(axis=0).max(axis=0)`, in one step.
- No `axis` at all: every axis disappears, and the result is one number.

## Overflow: `uint8` wraps around

```python
a = np.array([[10, 100, 200],
              [50, 150, 250]], dtype=np.uint8)
a + 10
# [[ 20 110 210]
#  [ 60 160   4]]     <- 250 + 10 = 260 = 256 + 4
a - 20
# [[246  80 180]     <- 10 - 20 = -10 = 246 - 256
#  [ 30 130 230]]
```

- The result of `uint8 + int` is `uint8`, computed **modulo 256**.
- No error, no warning.

## Other surprises

```python
a + 300       # OverflowError: Python integer 300 out of bounds for uint8
a * 1.5       # float64 array: [[ 15. 150. 300.] [ 75. 225. 375.]]
a.sum()       # 760 (NumPy uses a bigger type for sums)
```

The safe way back to an image:

```python
b = a * 1.5                                  # float64
c = np.clip(b, 0, 255).astype(np.uint8)      # [[ 15 150 255] [ 75 225 255]]
```

- `np.clip` — values below 0 become 0, above 255 become 255.
- `astype` — converts to another type. Without `clip`, out-of-range values give garbage.

## Exercises

Exercises 1–3 in the exercises file.

# Libraries

## Python image libraries

- **Pillow (PIL)**: "object oriented", keeps metadata, easy to install, slower.
- **OpenCV (`cv2`)**: written in C/C++ with a Python wrapper. Industry standard, optimized for speed.
  Images are NumPy arrays.
- **NumPy**: n-dimensional arrays with fast operations.
- **Matplotlib**: plots — and showing images.

```bash
pip install numpy opencv-python matplotlib pillow
```

## Command-line arguments: `sys.argv`

```bash
python ex04.py ../images/ocean.jpg
```

```python
import sys

print(sys.argv)          # ['ex04.py', '../images/ocean.jpg']
filename = sys.argv[1]   # the first argument after the program name
```

- `sys.argv` is a list of strings: the program name, then each word typed after it.
- No argument → `sys.argv` is `['ex04.py']`, and `sys.argv[1]` raises `IndexError`.
- A name with spaces needs quotes: `python ex04.py "my photo.jpg"`.
- The path is relative to the folder the terminal is in, not to the `.py` file.

## Checking the arguments

```python
import sys

if len(sys.argv) != 2:
    print("Usage: python ex04.py <image file>")
    sys.exit(1)

filename = sys.argv[1]
```

- `sys.exit(1)` stops the program. A non-zero value means "something went wrong".
- In VS Code, the ▷ Run button passes no arguments: run the program from the terminal instead.

## Reading an image with OpenCV

```python
import sys
import cv2

filename = sys.argv[1]      # check len(sys.argv) first, as before
img = cv2.imread(filename)
if img is None:
    print("failed to read", filename)
    sys.exit(1)
print(type(img), img.dtype, img.shape)
# <class 'numpy.ndarray'> uint8 (400, 300, 3)
print(img[0, 0])
# [122 133 117]   <- B, G, R !
```

- `cv2.imread` does **not** raise an error for a missing file — it returns `None`.
- `cv2.imread(name, cv2.IMREAD_GRAYSCALE)` → 2D array.

## Showing an image with Matplotlib

```python
import matplotlib.pyplot as plt

rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)   # OpenCV: BGR, Matplotlib: RGB
plt.imshow(rgb)
plt.savefig("rgb.png")    # save the figure to a file
plt.show()

gray = cv2.imread(filename, cv2.IMREAD_GRAYSCALE)
plt.imshow(gray, cmap="gray", vmin=0, vmax=255)
plt.show()
```

- Without `vmin=0, vmax=255`, Matplotlib stretches each gray image to its own min..max —
  and brightness changes become invisible.
- Call `plt.savefig` **before** `plt.show()`: once the window is closed, the figure is gone.

## The channels

![](media/show_image.png){width=100%}

`code/show_image.py`

## Brightness and contrast

- **Brightness**: add a constant to every pixel — `img + b`.
- **Contrast**: multiply every pixel by a factor — `img * k`.
- What happens to pixels that go above 255?

## NumPy vs OpenCV

```python
img + 100                  # NumPy: wraps around (modulo 256)
cv2.add(img, 100)          # OpenCV: saturates — above 255 becomes 255
```

NumPy, done right:

```python
img16 = img.astype(np.int16)           # room for values above 255
bright16 = img16 + 100                 # int16: no wrap-around
clipped = np.clip(bright16, 0, 255)    # back into 0..255 (still int16)
bright = clipped.astype(np.uint8)      # an image again
```

- Why `int16`? Because `uint8 + 100` already wrapped around before `clip` could see it.
- `code/brightness_contrast.py`

## The result

![](media/brightness_contrast.png){height=600}

## Exercise

Exercises 4–6 in the exercises file.

# Indexing and vectorization

## Indexing and slicing

```python
img[10, 20]          # one pixel: [B G R]
img[10, 20, 2]       # one value: the R of that pixel
img[:, :, 2]         # the R plane, shape (H, W)
img[100:200, 50:150] # a crop: rows 100..199, columns 50..149
img[::2, ::2]        # every second row and column: half size
img[::-1, :]         # rows in reverse: upside down
img[:, ::-1]         # columns in reverse: mirror
```

`start:stop:step` — like Python lists, but one per dimension.

## Views, not copies

```python
crop = img[100:200, 50:150]
crop[:] = 0              # img changes too!

crop = img[100:200, 50:150].copy()
crop[:] = 0              # img does not change
```

- Slicing gives a **view**: a new array object that uses the same memory.
- Fast (nothing is copied), but changes go to the original.
- Use `.copy()` when you need an independent array.

## 💡 Is it a view?

```python
crop = img[100:200, 50:150]
crop2 = img[100:200, 50:150].copy()

img.flags.owndata              # True: img owns its memory
crop.flags.owndata             # False: crop uses img's memory
crop.base is img               # True: base = the array that owns the memory
crop2.base                     # None: a copy owns its memory
np.shares_memory(img, crop)    # True
np.shares_memory(img, crop2)   # False
```

## 💡 View or copy?

```python
r = img[:, :, 2]               # one channel
np.shares_memory(img, r)       # True: a view
r[:] = 0                       # img has no red now

mask = img < 80
dark = img[mask]               # the dark values, shape (n,)
np.shares_memory(img, dark)    # False: a boolean mask gives a copy
dark[:] = 0                    # img does not change
img[mask] = 0                  # but this writes into img
```

## Broadcasting

```python
img.shape                               # (400, 300, 3)
weights = np.array([0.114, 0.587, 0.299])   # B, G, R
(img * weights).shape                   # (400, 300, 3)
```

- Shapes are compared from the **last** dimension.
- Sizes must be equal, or one of them must be 1 (or missing).
- `(400, 300, 3) * (3,)` → each pixel's 3 values are multiplied by the 3 weights.
- `img + 10` is broadcasting too: a scalar fits any shape.

## 💡 Broadcasting along other axes

```python
img.shape                               # (400, 300, 3)
m = img.mean(axis=2)                    # (400, 300): mean of each pixel
img - m                                 # ValueError!
m = img.mean(axis=2, keepdims=True)     # (400, 300, 1)
(img - m).shape                         # (400, 300, 3)
```

- `(400, 300)` is lined up from the right: 300 against 3 → error.
- `keepdims=True` keeps the squashed axis, with size 1.
- A size-1 axis is stretched to match: each pixel's mean is subtracted from its 3 channels.

## Broadcasting example: grayscale

The eye is most sensitive to green and least to blue:

$$Y = 0.299\,R + 0.587\,G + 0.114\,B$$

```python
weights = np.array([0.114, 0.587, 0.299])          # B, G, R
gray = (img * weights).sum(axis=2)                 # float64, shape (H, W)
gray = np.clip(gray, 0, 255).astype(np.uint8)

gray_cv = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)    # OpenCV: almost the same
```

- `img * weights` is **broadcasting**: `(H, W, 3) * (3,)` → each pixel's B, G, R times the 3 weights.
- `axis=2` — sum over the channels; the result has one dimension less.

## Boolean masks

```python
mask = gray > 200         # array of True/False, same shape as gray
mask.sum()                # how many pixels are brighter than 200
gray[mask] = 255          # set only those pixels
gray[gray < 50] = 0       # in one line

result = np.where(mask, 255, 0).astype(np.uint8)   # if / else for every pixel
```

## Timing code

```python
import time

start = time.perf_counter()
result = brighten_loop(img, 50)
elapsed = time.perf_counter() - start
print(f"{elapsed * 1000:.2f} ms")
```

- Measure, don't guess.
- Measure more than once — the first run is often slower.
- `code/loop_vs_numpy.py`

## Exercises

Exercises 7–10 in the exercises file.

# Point operations

## Point operations

The new value of a pixel depends only on its old value: `out = f(img)`.

![](media/point_ops.svg){width=100%}

- Dashed: `out = img` (no change). Above 255 or below 0: clipped.
- Brightness moves the line up; contrast makes it steeper.

## Contrast around the mean

```python
f = img.astype(np.float64)
m = f.mean()
out = (f - m) * 1.8 + m                        # stretch around the mean
out = np.clip(out, 0, 255).astype(np.uint8)
```

- `img * 1.8` stretches around **0**: the image also gets brighter (mean 123 → 221).
- `(img - m) * 1.8 + m` keeps the mean: dark gets darker, bright gets brighter.

## Min-max normalization

$$out = \frac{img - min}{max - min} \cdot 255$$

```python
f = img.astype(np.float64)
out = (f - f.min()) / (f.max() - f.min()) * 255
out = np.round(out).astype(np.uint8)            # already 0..255: no clip

out = cv2.normalize(img, None, 0, 255, cv2.NORM_MINMAX)   # OpenCV: the same
```

- The darkest pixel becomes 0, the brightest becomes 255.
- One very dark or very bright pixel is enough to spoil it.

## Min-max: an example

![](media/minmax_example.svg){width=100%}

- A pale image: min = 180, max = 210, a range of only 30.
- Min-max stretches it to 0..255: each step of 1 becomes a step of 255 / 30 = 8.5.

## Min-max: numbers

$$out = \frac{img - 180}{210 - 180} \cdot 255 = (img - 180) \cdot 8.5$$

| `img` | `img − 180` | `× 8.5` | `out` (rounded) |
|---|---|---|---|
| 180 | 0 | 0 | **0** |
| 190 | 10 | 85 | 85 |
| 195 | 15 | 127.5 | **128** |
| 200 | 20 | 170 | 170 |
| 210 | 30 | 255 | **255** |

- 195, halfway between min and max, goes to halfway between 0 and 255.
- 127.5 is not a `uint8` value: `np.round` and `cv2.normalize` both give 128.

## Min-max: result

![](media/minmax.png){height=600}

# Histograms

## What is a histogram?

![](media/hist_toy.svg){width=100%}

- For each value: how many pixels have it.
- The sum of the histogram is the number of pixels (16 here).
- Where the pixels are is lost — only how many.

## Computing a histogram: a loop

```python
hist = np.zeros(256, dtype=np.int64)
for v in img.ravel():
    hist[v] += 1
```

- `ravel()` — the image as one long 1D array.
- One Python step per pixel: 120,000 steps for a 400 × 300 image, ~25 ms.
- Why `int64`? A count can be as large as the number of pixels: `uint8` stops at 255, `int16` at 32,767.

## 💡 A loop over a list is faster

```python
hist = np.zeros(256, dtype=np.int64)   # a NumPy array
for v in img.ravel():                  # a NumPy array
    hist[v] += 1                       # ~25 ms

hist = [0] * 256                       # a Python list
for v in img.ravel().tolist():         # a list of Python ints
    hist[v] += 1                       # ~3 ms
```

- One element of a NumPy array is read as a new NumPy object (`np.uint8`, `np.int64`), and converted back when written: slow.
- A list holds Python `int`s: no conversions.
- NumPy is fast on whole arrays, slow one element at a time. Fastest: no Python loop at all (`np.bincount`, next).

## Computing a histogram: `np.bincount`

```python
hist = np.bincount(img.ravel(), minlength=256)   # ~0.15 ms
# hist: int64, shape (256,)

np.bincount(np.array([3, 3, 5]))                 # [0 0 0 2 0 1]
```

- Returns `hist`, where `hist[v]` = the number of pixels with value `v`.
- `minlength=256` — without it, the result stops at the largest value (5 above).
- Integers ≥ 0 only: a `float` image raises `TypeError`.

## Computing a histogram: `np.histogram`

```python
hist, edges = np.histogram(img, bins=256, range=(0, 256))   # ~2 ms
# hist: int64, shape (256,)
# edges: float64, shape (257,): 0, 1, 2, ..., 256

hist, edges = np.histogram(img, bins=8, range=(0, 256))
edges[:4]                # [ 0. 32. 64. 96.]: 8 bins, 32 values each
```

- Returns two arrays: the counts, and the bin edges (one more than the bins).
- Works with any numbers (also `float` images) and with wider bins.
- No `ravel()` needed: it flattens the image by itself.

## Computing a histogram: `cv2.calcHist`

```python
hist = cv2.calcHist([img], [0], None, [256], [0, 256])   # ~0.05 ms
hist.dtype            # float32
hist.shape            # (256, 1) in OpenCV 4, (256,) in OpenCV 5
hist = hist.ravel()   # (256,) in both
```

- The arguments are lists: images, channels, mask, number of bins, range.
- `[0]` — the channel; for a color image `[2]` is R (B, G, R!).
- Mask: `None` counts all pixels; a `uint8` mask counts only where it is not 0.
- Counts come back as `float32`, not integers.

## Drawing a histogram

```python
plt.bar(np.arange(256), hist, width=1)
plt.xlim(0, 255)
plt.show()

plt.hist(img.ravel(), bins=256, range=(0, 256))    # counts and draws
```

For a color image: one histogram per channel, `img[:, :, c]`.

## What a histogram tells

![](media/hist_examples.png){width=100%}

- Dark: on the left. Bright: on the right. Low contrast: narrow.
- Spikes and gaps: a point operation sent several values to one value, or skipped values.

# Histogram equalization

## An 8 × 8 image

:::: {.columns}
::: {.column width="50%"}
![](media/eq8_image.svg){width=100%}
:::
::: {.column width="50%"}
- 64 pixels, values 0..15 (4 bits, easier to read than 0..255).
- Do you see a letter? Its pixels are 8 and 9; the background is 6 and 7.
- In the corners: one 0, one 1, one 14, one 15.
- Min-max does nothing: the min is already 0, the max already 15.
:::
::::

## The idea

- Min-max stretches linearly: a narrow histogram becomes wide, but keeps its shape.
- Equalization: about the same number of pixels for every range of values.
- Values that many pixels have — get more room.
- The tool: the cumulative histogram (CDF).

## Its histogram

![](media/eq8_hist.svg){width=100%}

- Crowded: 6..9 hold 60 of the 64 pixels.
- Empty: 2..5 and 10..13. Rare: 0, 1, 14, 15 (the corners).

## The CDF, step by step

| value | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hist` | 1 | 1 | 0 | 0 | 0 | 0 | 8 | 34 | 14 | 4 | 0 | 0 | 0 | 0 | 1 | 1 |
| `cdf` | 1 | 2 | 2 | 2 | 2 | 2 | 10 | 44 | 58 | 62 | 62 | 62 | 62 | 62 | 63 | 64 |

- `cdf[v]` = how many pixels are ≤ `v`.
- Each step adds the pixels of one value: `cdf[v] = cdf[v − 1] + hist[v]`. In NumPy: `hist.cumsum()`.
- An empty value: the CDF stays flat. The last value: all 64 pixels.

## The CDF, drawn

![](media/eq8_cdf.svg){width=100%}

- Gray: the pixels below `v`. Blue: the pixels equal to `v`, added on top.

## 16 levels: cut the CDF into 16 bands

![](media/eq8_bands.svg){width=100%}

- 64 pixels, 16 levels: 4 pixels per level. Cut the height of the CDF into 16 bands of 4.
- New value = the band where the bar ends: 7 (`cdf` = 44) → band 10.
- Tall steps (many pixels) move far apart. Short steps (few pixels) end in the same band: merged.

## The mapping

$$new = round\left(15 \cdot \frac{cdf[v] - 1}{64 - 1}\right)$$

| value | 0 | 1 | 6 | 7 | 8 | 9 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|
| `cdf` | 1 | 2 | 10 | 44 | 58 | 62 | 63 | 64 |
| exact | 0 | 0.24 | 2.14 | 10.24 | 13.57 | 14.52 | 14.76 | 15 |
| new | **0** | **0** | 2 | 10 | 14 | **15** | **15** | **15** |

- 1 is the first non-zero `cdf`: the darkest value goes to 0, the brightest to 15.
- Here it gives exactly the bands of the previous slide.
- Values with no pixels are left out: their new value does not matter.

## The result

![](media/eq8_result.svg){height=560}

## The result: what happened

- The letter appeared: background 7 → 10, letter 8 → 14. One level apart before, four after.
- The background has most of the pixels, so it gets most of the range: it turns light gray.
- Stretched: 6..9 (4 values) now cover 2..15.
- The corners lost: 0, 1 → 0 and 14, 15 → 15 (one pixel each), and 9 joined them at 15.
  Min-max kept them apart and could not stretch anything.
- Gaps closed: 2..5 had no pixels, so 6 moved down to 2.
- Not flat: all 34 pixels of 7 still have one value. Equalization moves values apart or merges them; it never splits one.

## Equalization in NumPy

```python
hist = np.bincount(img.ravel(), minlength=256)
cdf = hist.cumsum()
cdf_min = cdf[cdf > 0].min()                     # the first non-zero value
lut = np.round(255 * (cdf - cdf_min) / (cdf[-1] - cdf_min))
lut = np.clip(lut, 0, 255).astype(np.uint8)
eq = lut[img]                                    # each pixel: lut[its value]

eq_cv = cv2.equalizeHist(img)                    # OpenCV: exactly the same
```

- `cdf[-1]` — the last value of the CDF: the number of pixels.
- `lut[img]` — an array as an index: each value in `img` picks its new value from `lut` (a *lookup table*).

## Equalization: result

![](media/equalize.png){width=100%}

- Orange: the CDF (0 to 1). After equalization it is close to a straight line.
- Not linear: it can also amplify noise and change the look of an image.

# Color models

## An example: dark red

![](media/red_rectangles_values.png){height=400}

- Three regions, all dark red, with low contrast. The (R, G, B) of each region is written on it.
- The file: `images/red_rectangles.png` (PNG, so the values are exact).

## Stretching R, G, B separately

![](media/color_stretch.png){width=100%}

- Min-max on each channel separately: R, G and B are each stretched to 0..255.
- The original is all dark red, but the result is green, light cyan and red. Why? Next slide.

## Stretching R, G, B separately: numbers

| region | original (R, G, B) | after stretching |
|---|---|---|
| background | <span class="swatch" style="background: rgb(120, 30, 25)"></span> (120, 30, 25) | <span class="swatch" style="background: rgb(0, 255, 0)"></span> (0, 255, 0) |
| top-left rectangle | <span class="swatch" style="background: rgb(135, 30, 28)"></span> (135, 30, 28) | <span class="swatch" style="background: rgb(153, 255, 255)"></span> (153, 255, 255) |
| bottom-right rectangle | <span class="swatch" style="background: rgb(145, 25, 25)"></span> (145, 25, 25) | <span class="swatch" style="background: rgb(255, 0, 0)"></span> (255, 0, 0) |

- Ranges: R 120..145, G 25..30, B 25..28. Each one becomes 0..255.
- G = 30 is the **largest** G in the image → 255, although 30 is very little green.
- A difference of 5 levels in G (invisible) becomes a difference of 255.
- The ratio between R, G and B is the color. To keep the color, change only the brightness.

## Stretching around each channel's mean

```python
f = img.astype(np.float64)
m = f.mean(axis=(0, 1))               # one mean per channel, shape (3,)
out = np.clip((f - m) * 2 + m, 0, 255).astype(np.uint8)
```

| region | original | ×2 | ×5 |
|---|---|---|---|
| background | <span class="swatch" style="background: rgb(120, 30, 25)"></span> (120, 30, 25) | <span class="swatch" style="background: rgb(117, 30, 24)"></span> (117, 30, 24) | <span class="swatch" style="background: rgb(110, 31, 24)"></span> (110, 31, 24) |
| top-left rectangle | <span class="swatch" style="background: rgb(135, 30, 28)"></span> (135, 30, 28) | <span class="swatch" style="background: rgb(147, 30, 30)"></span> (147, 30, 30) | <span class="swatch" style="background: rgb(185, 31, 39)"></span> (185, 31, 39) |
| bottom-right rectangle | <span class="swatch" style="background: rgb(145, 25, 25)"></span> (145, 25, 25) | <span class="swatch" style="background: rgb(167, 20, 24)"></span> (167, 20, 24) | <span class="swatch" style="background: rgb(235, 6, 24)"></span> (235, 6, 24) |

- A gentler stretch: differences are multiplied by 2 (or 5), not blown up to 255.
- The regions stay red. With ×5, the small differences start to show as color.

## The RGB color cube

:::: {.columns}
::: {.column width="55%"}
![](media/rgb_cube.png){width=100%}
:::
::: {.column width="45%"}
- Every color is a point (R, G, B) in a cube, 0..255 on each axis.
- Corners: black, white, red, green, blue, and their mixes: yellow, cyan, magenta.
- The diagonal from black to white: R = G = B, all the grays.
- Along the diagonal: brightness. Away from it: color.
:::
::::

## Looking along the gray diagonal

:::: {.columns}
::: {.column width="55%"}
![](media/hue_hexagon.png){width=100%}
:::
::: {.column width="45%"}
- Look at the cube from white toward black: a hexagon. All grays fall on the center.
- **Hue** (H): the angle around the center. Red 0°, yellow 60°, green 120°, ...
- The distance from the center is `max − min`: 0 for gray.
- **Saturation** (S): that distance, relative to the brightness.
:::
::::

## HSV of one pixel

(R, G, B) = (200, 150, 100): max = 200 (R), min = 100 (B).

$$V = \max(R, G, B) = 200$$

$$S = \frac{\max - \min}{\max} = \frac{100}{200} = 0.5$$

$$H = 60° \cdot \frac{G - B}{\max - \min} = 60° \cdot \frac{50}{100} = 30°$$

- In OpenCV (`uint8`): S → 0.5 · 255 → 127, and H → 30 / 2 = 15.
- This formula for H is for R as the max: the next slides show why, and the other cases.
- Gray (max = min): S = 0, and H has no meaning (OpenCV gives 0).

## How H is computed: remove the gray

![](media/hue_steps.svg){width=100%}

- Subtract the min: one channel becomes 0. What is left is a mix of two channels (here R and G).
- Divide by max − min: the largest becomes 1. The result is (1, 0.5, 0).

## How H is computed: walk along the edge

:::: {.columns}
::: {.column width="58%"}
![](media/hue_edge.svg){width=100%}
:::
::: {.column width="42%"}
- (1, t, 0) for t from 0 to 1: from red (1, 0, 0) to yellow (1, 1, 0), along one edge of the hexagon.
- Each edge is 60°. t = 0.5: halfway, H = 0° + 0.5 · 60° = 30°.
- R is the max, so t = (G − B) / (max − min), and H = t · 60°.
:::
::::

[G is the max: the edges next to green, starting from 120°. B is the max: next to blue, from 240°.
H moves evenly along the edge; away from its middle, the true angle differs a little (t = 0.75: H = 45°, the angle is 46°).]{.small}

## Calculating the angle: red corner

![](media/hue_red_corner.svg){width=100%}

- R is the max: start at red (0°). G > B: walk toward yellow. B > G: toward magenta.
- How far: (G − B) / (max − min) of an edge (60°). Below 0°: add 360°.

## Calculating the angle: three corners

![](media/hue_corners.svg){width=100%}

The max picks the corner. The other two channels pick the direction, and how far.

## The formula for H

$$
H = \begin{cases}
\phantom{120° + {}} 60° \cdot \dfrac{G - B}{\max - \min} & \text{if } R \text{ is the max} \\[2ex]
120° + 60° \cdot \dfrac{B - R}{\max - \min} & \text{if } G \text{ is the max} \\[2ex]
240° + 60° \cdot \dfrac{R - G}{\max - \min} & \text{if } B \text{ is the max} \\[2ex]
0 & \text{if } R = G = B
\end{cases}
$$

- A negative H (only when R is the max and B > G): add 360°.
- OpenCV (`uint8`) stores H / 2, so 0..179.

## Where the RGB point lies

![](media/hue_inside.svg){width=100%}

- More gray does not move the point: (180, 115, 50) + 50 = (230, 165, 100), the same spot.
- The distance from the center is max − min. The angle, H, is the same at every distance.

## HSV

- **H** (hue): which color — the angle around the gray center.
- **S** (saturation): how strong the color is, `(max − min) / max`. 0 = gray.
- **V** (value): the brightness, `max(R, G, B)`.

```python
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
```

![](media/hue_bar.png){width=75%}

- In `uint8`, H is **0..179** (degrees / 2): 360 does not fit in a byte. S and V are 0..255.

## HSV: channels

![](media/hsv_channels.png){width=100%}

## YCrCb

- **Y**: the brightness — the grayscale formula `0.299 R + 0.587 G + 0.114 B`.
- **Cr**, **Cb**: how much more red / blue than gray. 128 = none.

```python
ycc = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)    # the order: Y, Cr, Cb
y = ycc[:, :, 0]                                # the same as COLOR_BGR2GRAY
```

- Used in JPEG and in video: the eye is less sensitive to color than to brightness,
  so Cr and Cb can be stored with less detail.

## Change only the brightness

```python
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
hsv[:, :, 2] = cv2.equalizeHist(hsv[:, :, 2])    # or min-max on V
out = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

ycc = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
ycc[:, :, 0] = cv2.equalizeHist(ycc[:, :, 0])    # Y
out = cv2.cvtColor(ycc, cv2.COLOR_YCrCb2BGR)
```

- Convert, change one channel, convert back.
- H and S (or Cr and Cb) are not touched: the color stays.

## A real photo at night

```python
def stretch(ch):                          # one channel, uint8
    lo, hi = np.percentile(ch, [1, 99])   # skip the extreme 1%
    out = (ch.astype(np.float64) - lo) / (hi - lo) * 255
    return np.clip(out, 0, 255).astype(np.uint8)

per_channel = np.dstack([stretch(img[:, :, c]) for c in range(3)])
hsv[:, :, 2] = stretch(hsv[:, :, 2])      # only V
```

- Plain min-max does nothing here: the street lights are 255, and some shadows are 0.
- `np.percentile(ch, [1, 99])` — the values below which 1% and 99% of the pixels are.
- `np.dstack` — stacks the 3 stretched channels back into one `(H, W, 3)` image.

## A real photo at night: result

![](media/color_real.png){width=100%}

- 1%..99% ranges: B 2..111, G 6..118, R 4..146. B is stretched the most.
- B, G, R separately: average B / R goes from 0.70 to 0.94 — the orange cast of the street lights
  is mostly gone. The colors change (sometimes wanted: a simple white balance).
- Only V: average B / R stays 0.69 — the colors stay as they were, only brighter.

## Selecting by color

```python
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
mask = (h >= 15) & (h <= 35) & (s >= 100) & (v >= 100)   # yellow

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
out = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)   # gray, but 3 channels
out[mask] = img[mask]                          # color only in the mask
```

- `&` — "and", element by element. The parentheses are required.
- Red is at both ends of H: `(h <= 10) | (h >= 170)`.
- `cv2.inRange(hsv, (15, 100, 100), (35, 255, 255))` — the same mask, as 0 / 255.

## Selecting by color: result

![](media/hue_mask.png){height=600}

# Geometric transformations

## What we want to do

![](media/geom_intro.png){width=100%}

## Moving pixels

- Point operations change the **values** of the pixels.
- Geometric transformations change their **positions**: scale, rotate, translate, mirror.

![](media/point_vs_geometric.png){width=100%}

## Linear algebra reminder: matrix times a point

::: {.r-stack .big-math}
::: {.fragment .fade-out fragment-index=1}
$$
\begin{bmatrix}
\bbox[6px,border:2px solid transparent]{a \quad b} \\
\bbox[6px,border:2px solid transparent]{c \quad d}
\end{bmatrix}
\left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} x \\ y \end{matrix}} \right] =
\begin{bmatrix}
\bbox[6px,border:2px solid transparent]{a x + b y} \\
\bbox[6px,border:2px solid transparent]{c x + d y}
\end{bmatrix}
$$
:::
::: {.fragment .fade-in-then-out fragment-index=1}
$$
\begin{bmatrix}
\bbox[#fbe0c4,6px,border:2px solid #c06000]{a \quad b} \\
\bbox[6px,border:2px solid transparent]{c \quad d}
\end{bmatrix}
\left[ \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} x \\ y \end{matrix}} \right] =
\begin{bmatrix}
\bbox[#fbe0c4,6px,border:2px solid #c06000]{a x + b y} \\
\bbox[6px,border:2px solid transparent]{c x + d y}
\end{bmatrix}
$$
:::
::: {.fragment .fade-in fragment-index=2}
$$
\begin{bmatrix}
\bbox[6px,border:2px solid transparent]{a \quad b} \\
\bbox[#d6e2fb,6px,border:2px solid #2050c0]{c \quad d}
\end{bmatrix}
\left[ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{\begin{matrix} x \\ y \end{matrix}} \right] =
\begin{bmatrix}
\bbox[6px,border:2px solid transparent]{a x + b y} \\
\bbox[#d6e2fb,6px,border:2px solid #2050c0]{c x + d y}
\end{bmatrix}
$$
:::
:::

## Linear algebra reminder: identity

::: {.big-math}
$$
\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
\begin{bmatrix} x \\ y \end{bmatrix} =
\begin{bmatrix} 1 \cdot x + 0 \cdot y \\ 0 \cdot x + 1 \cdot y \end{bmatrix} =
\begin{bmatrix} x \\ y \end{bmatrix}
$$
:::

## Linear algebra reminder: scale

**Uniform scale**

::: {.mid-math}
$$
\begin{bmatrix} s & 0 \\ 0 & s \end{bmatrix}
\begin{bmatrix} x \\ y \end{bmatrix} =
\begin{bmatrix} s \cdot x + 0 \cdot y \\ 0 \cdot x + s \cdot y \end{bmatrix} =
\begin{bmatrix} s x \\ s y \end{bmatrix}
$$
:::

**Non-uniform scale**

::: {.mid-math}
$$
\begin{bmatrix} s_x & 0 \\ 0 & s_y \end{bmatrix}
\begin{bmatrix} x \\ y \end{bmatrix} =
\begin{bmatrix} s_x \cdot x + 0 \cdot y \\ 0 \cdot x + s_y \cdot y \end{bmatrix} =
\begin{bmatrix} s_x x \\ s_y y \end{bmatrix}
$$
:::

## Linear algebra reminder: rotation

$$
R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

For θ = 30°: cos 30° ≈ 0.866, sin 30° = 0.5.

$$
R(30°) = \begin{bmatrix} \cos 30° & -\sin 30° \\ \sin 30° & \cos 30° \end{bmatrix}
= \begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix}
$$

## Linear algebra reminder: rotating a rectangle

![](media/rot_points.svg){width=75% fig-align="center"}

- Rotate it by 30° around the origin: multiply each corner by R(30°).

## Linear algebra reminder: rotating each corner

Rotate it by 30° around the origin: multiply each corner by R(30°).

$$
\begin{aligned}
\begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix}
\begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{bmatrix}
&= \begin{bmatrix} 0.866 \cdot 1 - 0.5 \cdot 1 \\ 0.5 \cdot 1 + 0.866 \cdot 1 \end{bmatrix} =
\begin{bmatrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{bmatrix}
\\[8pt]
\begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix}
\begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{bmatrix}
&= \begin{bmatrix} 0.866 \cdot 1 - 0.5 \cdot 2 \\ 0.5 \cdot 1 + 0.866 \cdot 2 \end{bmatrix} =
\begin{bmatrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{bmatrix}
\\[8pt]
\begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix}
\begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix}
&= \begin{bmatrix} 0.866 \cdot 3 - 0.5 \cdot 1 \\ 0.5 \cdot 3 + 0.866 \cdot 1 \end{bmatrix} =
\begin{bmatrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{bmatrix}
\\[8pt]
\begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix}
\begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{bmatrix}
&= \begin{bmatrix} 0.866 \cdot 3 - 0.5 \cdot 2 \\ 0.5 \cdot 3 + 0.866 \cdot 2 \end{bmatrix} =
\begin{bmatrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{bmatrix}
\end{aligned}
$$

## Linear algebra reminder: before and after

![](media/rot_result.svg){width=75% fig-align="center"}

- Each point turned 30° counter-clockwise around the origin (dotted: its path, on a circle).

## Linear algebra reminder: try it

```{=html}
<div class="tryit">
  <div class="tryit-calc">
    <div class="tryit-eq">
      <table class="tryit-mat">
        <tr><td><input id="ti-a" value="0.866"></td><td><input id="ti-b" value="-0.5"></td></tr>
        <tr><td><input id="ti-c" value="0.5"></td><td><input id="ti-d" value="0.866"></td></tr>
      </table>
      <table class="tryit-mat">
        <tr><td><input id="ti-x" value="3" class="tryit-in"></td></tr>
        <tr><td><input id="ti-y" value="1" class="tryit-in"></td></tr>
      </table>
      <span class="tryit-op">=</span>
      <table class="tryit-mat">
        <tr><td id="ti-nx" class="tryit-out"></td></tr>
        <tr><td id="ti-ny" class="tryit-out"></td></tr>
      </table>
    </div>
    <div id="ti-steps" class="tryit-steps"></div>
    <p class="tryit-note">Change the point (orange) or the matrix. Faded: the rectangle, moved by the same matrix.</p>
    <button id="ti-reset">back to: rotate 30°, point (3, 1)</button>
  </div>
  <svg id="ti-plot" viewBox="0 0 420 420" width="480" height="480"></svg>
</div>
<script>
(function () {
  const ids = ["a", "b", "c", "d", "x", "y"];
  const start = {a: "0.866", b: "-0.5", c: "0.5", d: "0.866", x: "3", y: "1"};
  const rect = [[1, 1], [1, 2], [3, 1], [3, 2]];
  const el = id => document.getElementById("ti-" + id);
  const fmt = v => String(parseFloat(v.toFixed(3))).replace("-", "−");
  const par = v => v < 0 ? "(" + fmt(v) + ")" : fmt(v);
  const R = 5, S = 42, C = 210;                  // range -5..5, 42 px per unit, origin at the center
  const X = x => C + S * x, Y = y => C - S * y;  // math axes: y up
  const NS = "http://www.w3.org/2000/svg";
  function add(svg, tag, attrs, text) {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    svg.appendChild(e);
  }
  function draw(v, nx, ny) {
    const svg = el("plot");
    svg.innerHTML = "";
    for (let i = -R; i <= R; i++) {
      add(svg, "line", {x1: X(i), y1: Y(-R), x2: X(i), y2: Y(R), stroke: "#e4e4e4"});
      add(svg, "line", {x1: X(-R), y1: Y(i), x2: X(R), y2: Y(i), stroke: "#e4e4e4"});
    }
    add(svg, "line", {x1: X(-R), y1: Y(0), x2: X(R), y2: Y(0), stroke: "black"});
    add(svg, "line", {x1: X(0), y1: Y(-R), x2: X(0), y2: Y(R), stroke: "black"});
    add(svg, "text", {x: X(R) - 4, y: Y(0) - 6, "text-anchor": "end", "font-size": 19}, "x");
    add(svg, "text", {x: X(0) + 6, y: Y(R) + 16, "font-size": 19}, "y");
    if (!isFinite(nx) || !isFinite(ny)) return;
    const moved = rect.map(([px, py]) => [v.a * px + v.b * py, v.c * px + v.d * py]);
    for (const [pts, color] of [[rect, "#c06000"], [moved, "#2050c0"]]) {   // the rectangle, before and after
      const loop = [0, 2, 3, 1].map(i => X(pts[i][0]) + "," + Y(pts[i][1])).join(" ");
      add(svg, "polygon", {points: loop, fill: "none", stroke: color, "stroke-width": 1.5, opacity: 0.35});
      for (const [px, py] of pts) add(svg, "circle", {cx: X(px), cy: Y(py), r: 5, fill: color, opacity: 0.35});
    }
    for (const [px, py, color] of [[v.x, v.y, "#c06000"], [nx, ny, "#2050c0"]]) {
      add(svg, "line", {x1: X(0), y1: Y(0), x2: X(px), y2: Y(py), stroke: color, "stroke-dasharray": "4 4"});
      add(svg, "circle", {cx: X(px), cy: Y(py), r: 7, fill: color});
      const right = px > 2;                      // labels of points near the right edge go to the left
      add(svg, "text", {x: X(px) + (right ? -10 : 10), y: Y(py) - 10, fill: color, "font-size": 19,
                        "text-anchor": right ? "end" : "start"},
          "(" + fmt(px) + ", " + fmt(py) + ")");
    }
  }
  function update() {
    const v = {};
    for (const id of ids) v[id] = parseFloat(el(id).value.replace("−", "-"));
    const ok = ids.every(id => isFinite(v[id]));
    const nx = v.a * v.x + v.b * v.y, ny = v.c * v.x + v.d * v.y;
    el("nx").textContent = ok ? fmt(nx) : "?";
    el("ny").textContent = ok ? fmt(ny) : "?";
    el("steps").innerHTML = ok
      ? "new x = " + fmt(v.a) + " · " + par(v.x) + " + " + par(v.b) + " · " + par(v.y) + " = " + fmt(nx) + "<br>" +
        "new y = " + fmt(v.c) + " · " + par(v.x) + " + " + par(v.d) + " · " + par(v.y) + " = " + fmt(ny)
      : "Type a number in every box.";
    draw(v, ok ? nx : NaN, ok ? ny : NaN);
  }
  for (const id of ids) el(id).addEventListener("input", update);
  el("reset").addEventListener("click", () => { for (const id of ids) el(id).value = start[id]; update(); });
  update();
})();
</script>
```

## Linear algebra reminder: two transformations

First rotate by 30°, then stretch x by 2:

$$
\begin{aligned}
R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix}
&= \begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix}
\begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix} =
\begin{bmatrix} 2.098 \\ 2.366 \end{bmatrix}
\\[12pt]
S \begin{bmatrix} 2.098 \\ 2.366 \end{bmatrix}
&= \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}
\begin{bmatrix} 2.098 \\ 2.366 \end{bmatrix} =
\begin{bmatrix} {\color{#2050c0}{4.196}} \\ {\color{#2050c0}{2.366}} \end{bmatrix}
\end{aligned}
$$

Two multiplications for every point:

$$
S \, (R \, p)
$$

## Linear algebra reminder: combine the matrices

$$
S \, (R \, p) = (S \, R) \, p
$$

::: {.r-stack}
::: {.fragment .fade-out fragment-index=1}
$$
\begin{aligned}
S \, R &= \left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{2 \quad 0} \\ \bbox[6px,border:2px solid transparent]{0 \quad 1} \end{matrix} \right]
\left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} 0.866 \\ 0.5 \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} -0.5 \\ 0.866 \end{matrix}} \right]
\\[8pt]
&= \begin{bmatrix} \bbox[6px,border:2px solid transparent]{2 \cdot 0.866 + 0 \cdot 0.5} & \bbox[6px,border:2px solid transparent]{2 \cdot (-0.5) + 0 \cdot 0.866} \\ \bbox[6px,border:2px solid transparent]{0 \cdot 0.866 + 1 \cdot 0.5} & \bbox[6px,border:2px solid transparent]{0 \cdot (-0.5) + 1 \cdot 0.866} \end{bmatrix}
\\[8pt]
&= \begin{bmatrix} \bbox[6px,border:2px solid transparent]{1.732} & \bbox[6px,border:2px solid transparent]{-1} \\ \bbox[6px,border:2px solid transparent]{0.5} & \bbox[6px,border:2px solid transparent]{0.866} \end{bmatrix}
\end{aligned}
$$
:::
::: {.fragment .fade-in-then-out fragment-index=1}
$$
\begin{aligned}
S \, R &= \left[ \begin{matrix} \bbox[#fbe0c4,6px,border:2px solid #c06000]{2 \quad 0} \\ \bbox[6px,border:2px solid transparent]{0 \quad 1} \end{matrix} \right]
\left[ \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} 0.866 \\ 0.5 \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} -0.5 \\ 0.866 \end{matrix}} \right]
\\[8pt]
&= \begin{bmatrix} \bbox[#fbe0c4,6px,border:2px solid #c06000]{2 \cdot 0.866 + 0 \cdot 0.5} & \bbox[6px,border:2px solid transparent]{2 \cdot (-0.5) + 0 \cdot 0.866} \\ \bbox[6px,border:2px solid transparent]{0 \cdot 0.866 + 1 \cdot 0.5} & \bbox[6px,border:2px solid transparent]{0 \cdot (-0.5) + 1 \cdot 0.866} \end{bmatrix}
\\[8pt]
&= \begin{bmatrix} \bbox[#fbe0c4,6px,border:2px solid #c06000]{1.732} & \bbox[6px,border:2px solid transparent]{-1} \\ \bbox[6px,border:2px solid transparent]{0.5} & \bbox[6px,border:2px solid transparent]{0.866} \end{bmatrix}
\end{aligned}
$$
:::
::: {.fragment .fade-in-then-out fragment-index=2}
$$
\begin{aligned}
S \, R &= \left[ \begin{matrix} \bbox[#fbe0c4,6px,border:2px solid #c06000]{2 \quad 0} \\ \bbox[6px,border:2px solid transparent]{0 \quad 1} \end{matrix} \right]
\left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} 0.866 \\ 0.5 \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} -0.5 \\ 0.866 \end{matrix}} \right]
\\[8pt]
&= \begin{bmatrix} \bbox[6px,border:2px solid transparent]{2 \cdot 0.866 + 0 \cdot 0.5} & \bbox[#fbe0c4,6px,border:2px solid #c06000]{2 \cdot (-0.5) + 0 \cdot 0.866} \\ \bbox[6px,border:2px solid transparent]{0 \cdot 0.866 + 1 \cdot 0.5} & \bbox[6px,border:2px solid transparent]{0 \cdot (-0.5) + 1 \cdot 0.866} \end{bmatrix}
\\[8pt]
&= \begin{bmatrix} \bbox[6px,border:2px solid transparent]{1.732} & \bbox[#fbe0c4,6px,border:2px solid #c06000]{-1} \\ \bbox[6px,border:2px solid transparent]{0.5} & \bbox[6px,border:2px solid transparent]{0.866} \end{bmatrix}
\end{aligned}
$$
:::
::: {.fragment .fade-in-then-out fragment-index=3}
$$
\begin{aligned}
S \, R &= \left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{2 \quad 0} \\ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{0 \quad 1} \end{matrix} \right]
\left[ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{\begin{matrix} 0.866 \\ 0.5 \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} -0.5 \\ 0.866 \end{matrix}} \right]
\\[8pt]
&= \begin{bmatrix} \bbox[6px,border:2px solid transparent]{2 \cdot 0.866 + 0 \cdot 0.5} & \bbox[6px,border:2px solid transparent]{2 \cdot (-0.5) + 0 \cdot 0.866} \\ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{0 \cdot 0.866 + 1 \cdot 0.5} & \bbox[6px,border:2px solid transparent]{0 \cdot (-0.5) + 1 \cdot 0.866} \end{bmatrix}
\\[8pt]
&= \begin{bmatrix} \bbox[6px,border:2px solid transparent]{1.732} & \bbox[6px,border:2px solid transparent]{-1} \\ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{0.5} & \bbox[6px,border:2px solid transparent]{0.866} \end{bmatrix}
\end{aligned}
$$
:::
::: {.fragment .fade-in fragment-index=4}
$$
\begin{aligned}
S \, R &= \left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{2 \quad 0} \\ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{0 \quad 1} \end{matrix} \right]
\left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} 0.866 \\ 0.5 \end{matrix}} \; \bbox[#d6e2fb,6px,border:2px solid #2050c0]{\begin{matrix} -0.5 \\ 0.866 \end{matrix}} \right]
\\[8pt]
&= \begin{bmatrix} \bbox[6px,border:2px solid transparent]{2 \cdot 0.866 + 0 \cdot 0.5} & \bbox[6px,border:2px solid transparent]{2 \cdot (-0.5) + 0 \cdot 0.866} \\ \bbox[6px,border:2px solid transparent]{0 \cdot 0.866 + 1 \cdot 0.5} & \bbox[#d6e2fb,6px,border:2px solid #2050c0]{0 \cdot (-0.5) + 1 \cdot 0.866} \end{bmatrix}
\\[8pt]
&= \begin{bmatrix} \bbox[6px,border:2px solid transparent]{1.732} & \bbox[6px,border:2px solid transparent]{-1} \\ \bbox[6px,border:2px solid transparent]{0.5} & \bbox[#d6e2fb,6px,border:2px solid #2050c0]{0.866} \end{bmatrix}
\end{aligned}
$$
:::
:::

## Linear algebra reminder: one matrix

$$
(S \, R) \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix} =
\begin{bmatrix} 1.732 & -1 \\ 0.5 & 0.866 \end{bmatrix}
\begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix} =
\begin{bmatrix} 1.732 \cdot 3 - 1 \cdot 1 \\ 0.5 \cdot 3 + 0.866 \cdot 1 \end{bmatrix} =
\begin{bmatrix} {\color{#2050c0}{4.196}} \\ {\color{#2050c0}{2.366}} \end{bmatrix}
$$

- The same point as in two steps.
- Multiply the matrices once; then one multiplication for every point, however many transformations.

## Linear algebra reminder: the order matters

![](media/rot_scale_order.svg){width=100%}

- Faded: the original. Dashed: after the first step. Blue: the result.

## Linear algebra reminder: S R ≠ R S

$$
\begin{aligned}
S \, R &= \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}
\begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix}
= \begin{bmatrix} 1.732 & -1 \\ 0.5 & 0.866 \end{bmatrix}
\\[12pt]
R \, S &= \begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix}
\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}
= \begin{bmatrix} 1.732 & -0.5 \\ 1 & 0.866 \end{bmatrix}
\end{aligned}
$$

- In $S \, R \, p$, the matrix next to the point acts first: $R$, then $S$.

## Linear algebra reminder: translation

![](media/translate.svg){width=75% fig-align="center"}

::: {.mid-math}
$$
\begin{bmatrix} x \\ y \end{bmatrix} \to \begin{bmatrix} x + t_x \\ y + t_y \end{bmatrix}
$$
:::

## Linear algebra reminder: 2×2 can't translate

::: {.mid-math}
$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix} \begin{bmatrix} 0 \\ 0 \end{bmatrix} = \begin{bmatrix} a \cdot 0 + b \cdot 0 \\ c \cdot 0 + d \cdot 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
$$
:::

- A 2×2 matrix never moves the origin, so it cannot translate.

## Homogeneous coordinates

Add a third coordinate, always 1:

::: {.big-math}
$$
\begin{bmatrix} x \\ y \end{bmatrix} \to \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}
$$
:::

## Homogeneous coordinates: translation

::: {.r-stack}
::: {.fragment .fade-out fragment-index=1}
$$
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{1 \quad 0 \quad t_x} \\ \bbox[6px,border:2px solid transparent]{0 \quad 1 \quad t_y} \\ \bbox[6px,border:2px solid transparent]{0 \quad 0 \quad 1} \end{matrix} \right]
\left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} x \\ y \\ 1 \end{matrix}} \right] =
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{1 \cdot x + 0 \cdot y + t_x \cdot 1} \\ \bbox[6px,border:2px solid transparent]{0 \cdot x + 1 \cdot y + t_y \cdot 1} \\ \bbox[6px,border:2px solid transparent]{0 \cdot x + 0 \cdot y + 1 \cdot 1} \end{matrix} \right] =
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{x + t_x} \\ \bbox[6px,border:2px solid transparent]{y + t_y} \\ \bbox[6px,border:2px solid transparent]{1} \end{matrix} \right]
$$
:::
::: {.fragment .fade-in-then-out fragment-index=1}
$$
\left[ \begin{matrix} \bbox[#fbe0c4,6px,border:2px solid #c06000]{1 \quad 0 \quad t_x} \\ \bbox[6px,border:2px solid transparent]{0 \quad 1 \quad t_y} \\ \bbox[6px,border:2px solid transparent]{0 \quad 0 \quad 1} \end{matrix} \right]
\left[ \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} x \\ y \\ 1 \end{matrix}} \right] =
\left[ \begin{matrix} \bbox[#fbe0c4,6px,border:2px solid #c06000]{1 \cdot x + 0 \cdot y + t_x \cdot 1} \\ \bbox[6px,border:2px solid transparent]{0 \cdot x + 1 \cdot y + t_y \cdot 1} \\ \bbox[6px,border:2px solid transparent]{0 \cdot x + 0 \cdot y + 1 \cdot 1} \end{matrix} \right] =
\left[ \begin{matrix} \bbox[#fbe0c4,6px,border:2px solid #c06000]{x + t_x} \\ \bbox[6px,border:2px solid transparent]{y + t_y} \\ \bbox[6px,border:2px solid transparent]{1} \end{matrix} \right]
$$
:::
::: {.fragment .fade-in-then-out fragment-index=2}
$$
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{1 \quad 0 \quad t_x} \\ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{0 \quad 1 \quad t_y} \\ \bbox[6px,border:2px solid transparent]{0 \quad 0 \quad 1} \end{matrix} \right]
\left[ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{\begin{matrix} x \\ y \\ 1 \end{matrix}} \right] =
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{1 \cdot x + 0 \cdot y + t_x \cdot 1} \\ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{0 \cdot x + 1 \cdot y + t_y \cdot 1} \\ \bbox[6px,border:2px solid transparent]{0 \cdot x + 0 \cdot y + 1 \cdot 1} \end{matrix} \right] =
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{x + t_x} \\ \bbox[#d6e2fb,6px,border:2px solid #2050c0]{y + t_y} \\ \bbox[6px,border:2px solid transparent]{1} \end{matrix} \right]
$$
:::
::: {.fragment .fade-in fragment-index=3}
$$
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{1 \quad 0 \quad t_x} \\ \bbox[6px,border:2px solid transparent]{0 \quad 1 \quad t_y} \\ \bbox[#d9efd9,6px,border:2px solid #2a7a3a]{0 \quad 0 \quad 1} \end{matrix} \right]
\left[ \bbox[#d9efd9,6px,border:2px solid #2a7a3a]{\begin{matrix} x \\ y \\ 1 \end{matrix}} \right] =
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{1 \cdot x + 0 \cdot y + t_x \cdot 1} \\ \bbox[6px,border:2px solid transparent]{0 \cdot x + 1 \cdot y + t_y \cdot 1} \\ \bbox[#d9efd9,6px,border:2px solid #2a7a3a]{0 \cdot x + 0 \cdot y + 1 \cdot 1} \end{matrix} \right] =
\left[ \begin{matrix} \bbox[6px,border:2px solid transparent]{x + t_x} \\ \bbox[6px,border:2px solid transparent]{y + t_y} \\ \bbox[#d9efd9,6px,border:2px solid #2a7a3a]{1} \end{matrix} \right]
$$
:::
:::

## Homogeneous coordinates: rotation and scale

Rotation and scale get one more row and column: zeros, and 1 at the bottom.

$$
\begin{bmatrix} s_x & 0 & {\color{#c06000}{0}} \\ 0 & s_y & {\color{#c06000}{0}} \\ {\color{#c06000}{0}} & {\color{#c06000}{0}} & {\color{#c06000}{1}} \end{bmatrix}\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} s_x x \\ s_y y \\ 1 \end{bmatrix}
$$

$$
\begin{bmatrix} \cos\theta & -\sin\theta & {\color{#c06000}{0}} \\ \sin\theta & \cos\theta & {\color{#c06000}{0}} \\ {\color{#c06000}{0}} & {\color{#c06000}{0}} & {\color{#c06000}{1}} \end{bmatrix}\begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} x \cos\theta - y \sin\theta \\ x \sin\theta + y \cos\theta \\ 1 \end{bmatrix}
$$

- The same results as with 2×2; the 1 stays 1.

## Homogeneous coordinates: everything is 3×3

::: {style="font-size: 85%"}
$$
T = \begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}\qquad R = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}\qquad S = \begin{bmatrix} s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$
:::

Combine transformations by multiplying matrices, as before:

$M = T \, R \, S$ (first $S$, then $R$, then $T$).

With scale and rotation expanded to 3×3, they can be multiplied with translation:
any set of transformations combines into one matrix.

## Rotating around the center

With translation, we can rotate around the rectangle's center $c = (2, 1.5)$.

::: {.r-stack}
![](media/center_step1.svg){.fragment .fade-out fragment-index=1 width=580px}

![](media/center_step2.svg){.fragment .fade-in-then-out fragment-index=1 width=580px}

![](media/center_step3.svg){.fragment .fade-in-then-out fragment-index=2 width=580px}

![](media/center_step4.svg){.fragment .fade-in fragment-index=3 width=580px}
:::

## Homogeneous coordinates: M = T(c) R T(−c)

$$
\begin{aligned}
M &= T(c) \, R(30°) \, T(-c) \\[8pt]
&= \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1.5 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} 0.866 & -0.5 & 0 \\ 0.5 & 0.866 & 0 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} 1 & 0 & -2 \\ 0 & 1 & -1.5 \\ 0 & 0 & 1 \end{bmatrix} \\[8pt]
&= \begin{bmatrix} 0.866 & -0.5 & 1.018 \\ 0.5 & 0.866 & -0.799 \\ 0 & 0 & 1 \end{bmatrix}
\end{aligned}
$$

- Right to left: first $T(-c)$, then $R$, then $T(c)$.
- The translations choose the center of the rotation.

## In NumPy: matrix times a point

```python
np.set_printoptions(precision=3)     # print 3 digits after the point

t = np.deg2rad(30)
R = np.array([[np.cos(t), -np.sin(t)],
              [np.sin(t),  np.cos(t)]])
p = np.array([3, 1])

R @ p          # [2.098 2.366]       matrix times a point
R * p          # [[ 2.598 -0.5  ]    element by element (broadcasting)!
               #  [ 1.5    0.866]]
```

- `@` is matrix multiplication; `*` is not.

## In NumPy: combining matrices

```python
S = np.array([[2, 0],
              [0, 1]])

S @ R          # [[ 1.732 -1.   ]
               #  [ 0.5    0.866]]
R @ S          # [[ 1.732 -0.5  ]    not the same as S @ R
               #  [ 1.     0.866]]

S @ (R @ p)    # [4.196 2.366]       two steps
(S @ R) @ p    # [4.196 2.366]       one matrix: the same point
```

## Multiple coordinates at once

Instead of multiplying each $(x, y)$ on its own: put them as the columns of one matrix $P$, and multiply once.

::: {.r-stack .small-math}
::: {.fragment .fade-out fragment-index=1}
$$
\bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{bmatrix}}
$$

$$
P = \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right]
$$

$$
R \, P = \begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix} \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right] = \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{matrix}} \right]
$$
:::
::: {.fragment .fade-in-then-out fragment-index=1}
$$
\bbox[#fbe0c4,6px,border:2px solid #c06000]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{bmatrix}}
$$

$$
P = \left[ \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right]
$$

$$
R \, P = \begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix} \left[ \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right] = \left[ \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{matrix}} \right]
$$
:::
::: {.fragment .fade-in-then-out fragment-index=2}
$$
\bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{bmatrix}} \quad \bbox[#fbe0c4,6px,border:2px solid #c06000]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{bmatrix}}
$$

$$
P = \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right]
$$

$$
R \, P = \begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix} \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right] = \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{matrix}} \right]
$$
:::
::: {.fragment .fade-in-then-out fragment-index=3}
$$
\bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{bmatrix}} \quad \bbox[#fbe0c4,6px,border:2px solid #c06000]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{bmatrix}}
$$

$$
P = \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right]
$$

$$
R \, P = \begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix} \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right] = \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{matrix}} \right]
$$
:::
::: {.fragment .fade-in fragment-index=4}
$$
\bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{bmatrix}} \quad \bbox[6px,border:2px solid transparent]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{bmatrix}} \quad \bbox[#fbe0c4,6px,border:2px solid #c06000]{R \begin{bmatrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{bmatrix} = \begin{bmatrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{bmatrix}}
$$

$$
P = \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right]
$$

$$
R \, P = \begin{bmatrix} 0.866 & -0.5 \\ 0.5 & 0.866 \end{bmatrix} \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{1}} \\ {\color{#c06000}{2}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{1}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#c06000}{3}} \\ {\color{#c06000}{2}} \end{matrix}} \right] = \left[ \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{0.366}} \\ {\color{#2050c0}{1.366}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{-0.134}} \\ {\color{#2050c0}{2.232}} \end{matrix}} \; \bbox[6px,border:2px solid transparent]{\begin{matrix} {\color{#2050c0}{2.098}} \\ {\color{#2050c0}{2.366}} \end{matrix}} \; \bbox[#fbe0c4,6px,border:2px solid #c06000]{\begin{matrix} {\color{#2050c0}{1.598}} \\ {\color{#2050c0}{3.232}} \end{matrix}} \right]
$$
:::
:::

## In NumPy: a loop over the points

```python
points = [(1, 1), (1, 2), (3, 1), (3, 2)]

for x, y in points:                  # a Python loop
    print(R @ np.array([x, y]))      # one matrix multiplication per point

# [0.366 1.366]
# [-0.134  2.232]
# [2.098 2.366]
# [1.598 3.232]
```

## In NumPy: all the points at once

```python
P = np.array([[1, 1, 3, 3],          # x of the four points
              [1, 2, 1, 2]])         # y of the four points

R @ P          # [[ 0.366 -0.134  2.098  1.598]
               #  [ 1.366  2.232  2.366  3.232]]
```

- Instead of the loop: one `@` rotates all four points, one in each column.
- NumPy multiplies matrices very fast: for the millions of pixels of an image,
  one `@` on a matrix of coordinates is much faster than a loop over the points.

## In NumPy: homogeneous coordinates

```python
P3 = np.vstack([P, np.ones(4)])      # add a row of 1s

T = np.array([[1, 0, 1],             # translate by (1, 1.5)
              [0, 1, 1.5],
              [0, 0, 1]])

T @ P3         # [[2.  2.  4.  4. ]
               #  [2.5 3.5 2.5 3.5]
               #  [1.  1.  1.  1. ]]
```

## Images: y points down

![](media/y_down.svg){width=100%}

- In an image the origin is the top-left pixel, and y grows **downward**.
- The same matrix and the same numbers: on the screen, the rotation now looks **clockwise**.

## Images: (x, y) and img[row, col]

- The pixel in row `r`, column `c` is the point `(x, y) = (c, r)`: x is the column, y is the row.
- NumPy indexes the row first: `img[y, x]`.
- `img.shape` is `(h, w, 3)`: the height (number of rows) first.

```python
img = np.zeros((300, 400, 3), np.uint8)
img.shape          # (300, 400, 3): 300 rows (h), 400 columns (w)
img[10, 50]        # the pixel at x = 50, y = 10
```

## Images: rotating around the center

![](media/rect_center.svg){width=100%}

- `R` alone rotates around `(0, 0)`, the top-left corner.
- Around the center `c`: move `c` to the origin, rotate, move back: `T(c) @ R @ T(−c)`.

## Rotating around the center: code

```python
cx, cy = (w - 1) / 2, (h - 1) / 2          # the center pixel
to_origin = np.array([[1, 0, -cx],
                      [0, 1, -cy],
                      [0, 0, 1]])
back = np.array([[1, 0, cx],
                 [0, 1, cy],
                 [0, 0, 1]])
M = back @ rotate @ to_origin               # rotate: R as a 3x3 matrix
```

- The center stays in place; every other point turns around it.

## OpenCV: coordinates

- OpenCV uses image coordinates: the origin is the top-left pixel, x to the right, **y down**. Nothing is flipped.
- Everything is in **(x, y)** order, the column first, the reverse of `img[row, col]`:
  - a point is `(x, y)`;
  - a size is `(width, height)`, the reverse of `img.shape`;
  - a transformation is the top two rows of our 3×3 matrix, `M[:2]`, applied to `(x, y, 1)`.

```python
h, w = img.shape[:2]
out = cv2.warpAffine(img, M[:2], (w, h))     # the size: (width, height)
```

- So the matrices from the previous slides work as they are.

## OpenCV: which way does it rotate?

- Our `R(θ)` with θ > 0 turns **clockwise** on the screen, because y points down.
- `cv2.getRotationMatrix2D(center, angle, scale)` turns **counter-clockwise** on the screen for angle > 0:
  it builds `R(−angle)`.

```python
cv2.getRotationMatrix2D((0, 0), -30, 1.0)
# [[ 0.866 -0.5    0.   ]
#  [ 0.5    0.866  0.   ]]      our R(30°), with a third column of 0s

cv2.getRotationMatrix2D((cx, cy), -30, 1.0)
# the same as M[:2] from "Rotating around the center: code"
```

## OpenCV: a test

```python
img = np.zeros((21, 21), np.uint8)
img[10, 15] = 255           # one pixel, right of the center (10, 10)

M = cv2.getRotationMatrix2D((10, 10), 90, 1.0)
out = cv2.warpAffine(img, M, (21, 21))
np.argwhere(out == 255)     # [[ 5 10]]: row 5, above the center

M = cv2.getRotationMatrix2D((10, 10), -90, 1.0)   # our R(90°)
out = cv2.warpAffine(img, M, (21, 21))
np.argwhere(out == 255)     # [[15 10]]: row 15, below the center
```

- With angle 90 the pixel goes up (counter-clockwise); with our `R(90°)` it goes down (clockwise).

# Warping images

## Forward mapping: holes

![](media/forward_holes.png){height=420}

- Forward: for each **source** pixel, compute where it goes, and round.
- Some output pixels get no value (holes), others get two.

## Backward mapping

![](media/backward_idea1.png){.nostretch height=400}

- We start with an **empty** output image (white) and a source image with colors.
- What color should each output pixel get?

## Backward mapping

![](media/backward_idea2.png){.nostretch height=400}

- Take the center of each output pixel and apply the **inverse** transformation `M⁻¹`.
- It lands somewhere inside the source image, usually **between** pixel centers.

## Backward mapping

![](media/backward_idea3.png){.nostretch height=400}

- The output pixel gets the color found at that place in the source.
- Nearest pixel center → **nearest neighbor**. But the point is between 4 pixels: why not mix them? → interpolation.

## Backward mapping: summary

- For each **output** pixel `(x, y)`: where did it come from?
  `(sx, sy, 1) = M⁻¹ (x, y, 1)` — the inverse matrix.
- Every output pixel gets exactly one value: no holes.
- `(sx, sy)` is usually not a whole number → interpolation.
- If `(sx, sy)` is outside the source image: black.

## Backward mapping: a loop

```python
M_inv = np.linalg.inv(M)                 # the inverse, computed once
out = np.zeros_like(img)
for y in range(h):
    for x in range(w):
        sx, sy, _ = M_inv @ (x, y, 1)    # where does (x, y) come from?
        c, r = round(sx), round(sy)      # the nearest source pixel
        if 0 <= r < h and 0 <= c < w:
            out[y, x] = img[r, c]
```

- `round` — **nearest neighbor**: the value of the closest pixel.
- About 1 second for a 400 × 300 image.

## Interpolation

![](media/interpolation_compare.png){width=100%}

- **Nearest neighbor**: the closest pixel. Fast, blocky.
- **Bilinear**: a weighted average of the 4 surrounding pixels. Smooth.
- **Bicubic**: 16 pixels (4 × 4). Sharper edges, slower.

## Bilinear interpolation

:::: {.columns}
::: {.column width="45%"}
![](media/bilinear.svg){width=100%}
:::
::: {.column width="55%"}
- `fx`, `fy` — the fractional parts of `sx`, `sy`.
- Top, along x: 10 + 0.3 · (20 − 10) = 13.
- Bottom, along x: 30 + 0.3 · (40 − 30) = 33.
- Then along y: 13 + 0.6 · (33 − 13) = **25**.
- The closer a corner, the larger its weight.
:::
::::

## Where exactly is a pixel?

![](media/pixel_centers.svg){.nostretch width=42%}

- Resize ×2, matching the **centers**: `src = (dst + 0.5) / 2 − 0.5`.
- `cv2.resize`: `[0 100 200 250]` → `[0 25 75 125 175 212.5 237.5 250]`
- `src = dst / 2`: `[0 50 100 150 200 225 250 250]` — half a pixel off.
- No 0.5: `cv2.warpAffine`, `INTER_NEAREST`. With 0.5: `INTER_NEAREST_EXACT`.

## A vectorized warp

```python
ys, xs = np.indices((h, w))                  # y, x of every output pixel
coords = np.stack([xs.ravel(), ys.ravel(), np.ones(h * w)])   # (3, h*w)
sx, sy, _ = np.linalg.inv(M) @ coords        # all pixels in one product
c = np.round(sx).astype(int).reshape(h, w)
r = np.round(sy).astype(int).reshape(h, w)

inside = (r >= 0) & (r < h) & (c >= 0) & (c < w)
out = np.zeros_like(img)
out[inside] = img[r[inside], c[inside]]      # all pixels at once
```

- `np.indices((2, 3))` → y: `[[0 0 0] [1 1 1]]`, x: `[[0 1 2] [0 1 2]]`.
- `img[r, c]` with arrays `r`, `c`: one pixel for each pair `(r[i], c[i])`.

## The result

![](media/warp_result.png){width=100%}

- Bilinear in NumPy and bilinear in `cv2.warpAffine` differ by at most 1–2 inside the image.

## OpenCV: two steps

```python
M = cv2.getRotationMatrix2D((cx, cy), 30, 1.0)   # step 1: build a 2x3 matrix (no image yet)
out = cv2.warpAffine(img, M, (w, h))             # step 2: warp the image with it
```

- `cv2` is the Python module of OpenCV: both functions live in it.
- `getRotationMatrix2D` only **computes numbers**: the top two rows of a 3 × 3 matrix.
- `warpAffine` does the **warping**: backward mapping, interpolation and borders, in fast compiled code.

## OpenCV: getRotationMatrix2D

```python
M = cv2.getRotationMatrix2D(center, angle, scale)
#   center = (cx, cy): the point that stays in place, as (x, y)
#   angle:  in degrees, counter-clockwise on the screen
#   scale:  1.0 keeps the size
```

With `a = scale · cos(angle)` and `b = scale · sin(angle)`:

```
[[ a   b   (1 − a) · cx − b · cy ]
 [−b   a   b · cx + (1 − a) · cy ]]
```

- It is `T(c) · R · S · T(−c)`, "rotate around a point", with the last row dropped.
- Example: `((100, 50), 30, 2.0)` → `[[1.73 1 −123.2], [−1 1.73 63.4]]`.

## OpenCV: warpAffine

```python
out = cv2.warpAffine(src, M, dsize, flags=cv2.INTER_LINEAR,
                     borderMode=cv2.BORDER_CONSTANT, borderValue=0)
```

- `M`: a 2 × 3 matrix from the **source to the output**, like ours. OpenCV inverts it by itself.
- `dsize`: the size of the **output**, `(width, height)`. It need not match the input.
- `flags`: the interpolation (`INTER_NEAREST`, `INTER_LINEAR`, `INTER_CUBIC`).
- `borderMode`, `borderValue`: what to use where the source position is outside the image.

## OpenCV: what warpAffine computes

```python
M_inv = invert(M)                              # once
for y in range(h_out):
    for x in range(w_out):
        sx, sy = M_inv @ (x, y, 1)             # backward mapping: where does it come from?
        out[y, x] = interpolate(src, sx, sy)   # outside the image: the border value
```

- The same idea as our loop, in compiled code (about 0.3 ms instead of 1000 ms).
- With `INTER_NEAREST` it gives exactly our result.
  With bilinear, at most 2 gray levels apart inside the image.
- It uses **indices as positions**: `(0, 0)` is the center of the top-left pixel.

## OpenCV: borders

![](media/opencv_borders.png){.nostretch height=300}

- A rotated, shrunk image (30°, scale 0.7) with three `borderMode` values.
- Flags can be combined: `cv2.INTER_NEAREST | cv2.WARP_INVERSE_MAP` (`WARP_INVERSE_MAP`: `M` is already the output → source map).

## OpenCV: two conventions

```python
row = np.array([[0, 100, 200, 250]], np.uint8)
M = np.array([[2, 0, 0], [0, 1, 0]], float)            # scale x by 2

cv2.resize(row, (8, 1))
# [0 25 75 125 175 213 238 250]

cv2.warpAffine(row, M, (8, 1), borderMode=cv2.BORDER_REPLICATE)
# [0 50 100 150 200 225 250 250]
```

- `cv2.resize` matches the **centers** of the pixels (the half pixel, as in our slides).
- `cv2.warpAffine` uses indices as positions: a scale matrix keeps pixel 0 in place, so the result is lopsided.
- Rotation about the center needs no fix, if the center is `((w − 1) / 2, (h − 1) / 2)`.

## OpenCV: resize

```python
small = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
big = cv2.resize(img, (2 * w, 2 * h), interpolation=cv2.INTER_CUBIC)
```

- Give either the output size `dsize = (width, height)` or the factors `fx`, `fy`.
- Sizes in OpenCV are **(width, height)**: the opposite of `img.shape`.
- Shrinking: `INTER_AREA` averages the pixels; nearest and bilinear skip pixels.

## How fast?

Rotating a 400 × 300 color image by 30°:

| | time |
|---|---|
| Python loop, nearest | ~1000 ms |
| NumPy, nearest | ~10 ms |
| NumPy, bilinear | ~45 ms |
| `cv2.warpAffine`, bilinear | ~0.3 ms |

- Loop → NumPy: ~100× faster. NumPy → OpenCV: ~100× faster again.
- OpenCV's first call is slower (~100 ms): measure more than once.

# Convolution

## Neighborhood operations

![](media/conv_kinds.png){.nostretch height=380}

- New: each output pixel is computed from a small **window** of input pixels.

## One tool, many effects

![](media/conv_effects.png){.nostretch height=400}

- Each one is the same operation, with a different small table of weights: the **kernel**.

## The kernel

$$
\text{kernel} = \begin{bmatrix} -1 & 2 & 1 \\ -2 & 1 & -3 \\ 3 & 0 & -1 \end{bmatrix}
$$

- A small matrix of numbers, usually 3 × 3 or 5 × 5 (odd, so it has a center).
- It **slides** over the image. At each position: multiply each pixel by the kernel cell on top of it, and **add up**.
- The sum is one pixel of the output.

## Sliding the kernel

![](media/conv_step_0.png){.nostretch height=440}

## Sliding the kernel

![](media/conv_step_1.png){.nostretch height=440}

## Sliding the kernel

![](media/conv_step_2.png){.nostretch height=440}

## Sliding the kernel

![](media/conv_step_3.png){.nostretch height=440}

## Try it

- Step by step, one multiplication at a time:
  [cross_correlation_sliding_window.html](https://nadavaharoni.github.io/Image-Processing-5787/demos/cross_correlation_sliding_window.html)
- The same example with padding (later in this section):
  [cross_correlation_padding_modes.html](https://nadavaharoni.github.io/Image-Processing-5787/demos/cross_correlation_padding_modes.html)

## Convolution versus cross-correlation

Strictly, what we just did is called **cross-correlation**:

$$
\text{out}[r, c] = \sum_{i=0}^{2} \sum_{j=0}^{2} \text{kernel}[i, j] \cdot \text{img}[r + i,\, c + j]
$$

In mathematics, **convolution** reads the kernel from the other end:

$$
\text{out}[r, c] = \sum_{i=0}^{2} \sum_{j=0}^{2} \text{kernel}[2 - i,\, 2 - j] \cdot \text{img}[r + i,\, c + j]
$$

The same sliding sum, with the kernel **rotated by 180°**.

## Convolution: rotated kernel

$$
\begin{bmatrix} -1 & 2 & 1 \\ -2 & 1 & -3 \\ 3 & 0 & -1 \end{bmatrix}
\quad \xrightarrow{\text{rotate } 180°} \quad
\begin{bmatrix} -1 & 0 & 3 \\ -3 & 1 & -2 \\ 1 & 2 & -1 \end{bmatrix}
$$

- Upside down **and** left to right (not the transpose). On our example: −107, −107, 92, 101 instead of −101, −101, 80, 107.
- Symmetric kernels (blur, Gaussian) do not change: no difference.
- Image processing and neural networks say "convolution" for both; `cv2.filter2D` and CNN libraries compute cross-correlation.
- In this course: **convolution** = the sliding weighted sum.

## Formula and NumPy implementation

For a 3 × 3 kernel:

$$
\text{out}[r, c] = \sum_{i=0}^{2} \sum_{j=0}^{2} \text{kernel}[i, j] \cdot \text{img}[r + i,\, c + j]
$$

In NumPy: slice the window, multiply, sum:

```python
window = img[r:r + 3, c:c + 3]       # 3 x 3 neighborhood (a view, no copy)
value = np.sum(window * kernel)      # * is elementwise, not a matrix product
```

## Kernels: fractions and negative numbers

$$
\text{average (box blur)} = \begin{bmatrix} \frac19 & \frac19 & \frac19 \\ \frac19 & \frac19 & \frac19 \\ \frac19 & \frac19 & \frac19 \end{bmatrix}
= \frac19 \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}
$$

- Kernels often have fractions (an average) and negative numbers (a difference).
- So the result is often **not** in `0 … 255`: in our example, `-101`, `-101`, `80`, `107`.

## Types and ranges

- Compute in `float`: `out = np.zeros((out_h, out_w), dtype=np.float64)`.
- `window * kernel` with a `float` kernel is `float64`: no overflow, even if `img` is `uint8`.
- A sharpening kernel gave values from −106 to 355 on our test image.
- Back to an image: `np.clip(out, 0, 255).round().astype(np.uint8)`.
- Weights that add up to 1 keep the brightness (blur, sharpen). Weights that add up to 0 give values around 0 (edges).

## Convolution in NumPy

```python
def filter_loop(img, kernel):
    h, w = img.shape
    kh, kw = kernel.shape                         # odd sizes, e.g. 3 x 3
    out = np.zeros((h - kh + 1, w - kw + 1), dtype=np.float64)
    for r in range(out.shape[0]):
        for c in range(out.shape[1]):
            window = img[r:r + kh, c:c + kw]      # the neighborhood
            out[r, c] = np.sum(window * kernel)
    return out
```

- `float64`, not `uint8`: the results can be negative or above 255.
- The output is smaller than the image (more on this soon).

## Which pixel is out[r, c]?

![](media/conv_center.png){.nostretch height=320}

- The loop puts the window's **top-left corner** at `(r, c)`: `out[r, c]` comes from `img[r:r + 3, c:c + 3]`, whose center is `img[r + 1, c + 1]`.
- So `out[r, c]` belongs to the pixel `(r + 1, c + 1)`. This follows from how we wrote the loop.

## Or: index by the center

```python
out = np.zeros((h, w))
for r in range(1, h - 1):                         # skip the first and last row
    for c in range(1, w - 1):
        window = img[r - 1:r + 2, c - 1:c + 2]    # centered on (r, c)
        out[r, c] = np.sum(window * kernel)
```

- Now `out[r, c]` belongs to `img[r, c]`. The output has the size of the image, and its border stays 0.
- The same numbers, one pixel over: only the indexing changed.
- With padding (later), the first loop gives this too.

## Boundaries: the output is smaller

![](media/conv_valid.png){.nostretch height=330}

- If the window must fit inside the image, the output is `(h − kh + 1) × (w − kw + 1)`.
- Our 4 × 4 example gave 2 × 2. A 400 × 300 image and a 3 × 3 kernel give 398 × 298: the border is lost.

## Boundaries: padding

![](media/conv_padding.png){.nostretch height=300}

- Add a frame of extra pixels around the image, then slide the kernel as before: the output has the size of the image.
- Three ways to fill the frame: **zeros**, **copy the edge**, or **mirror**.

## Boundaries: padding in code

```python
padded = np.pad(img, 1, mode="edge")   # a frame of 1 pixel, for a 3 x 3 kernel
out = filter_loop(padded, kernel)      # the same size as img
```

- For a `k × k` kernel, the frame is `k // 2` pixels wide: 1 for 3 × 3, 2 for 5 × 5.
- `mode`: `"constant"` (zeros), `"edge"` (copy the edge), `"reflect"` (mirror).
- `cv2.filter2D` pads by itself. By default it mirrors (`cv2.BORDER_REFLECT_101`, the same as `mode="reflect"`);
  choose another way with `borderType=`.

## Boundaries: zeros darken the border

![](media/conv_zero_border.png){.nostretch height=330}

- A 15 × 15 average: in the corner, only 8 × 8 = 64 of the 225 window pixels are inside the image, the rest are zeros.
- So the average drops: about 119 → 42 in the corner. Mirroring fills the frame with similar values: about 116.

## Boundary example: blur, zeros

![](media/pad_blur_constant.png){.nostretch height=380}

- The frame is 0: every window on the border averages in zeros. The whole border gets darker.

## Boundary example: blur, mirror

![](media/pad_blur_reflect.png){.nostretch height=380}

- The frame mirrors the image (40 80 → 80 40 80): the border keeps about the brightness of its neighbors.

## Boundary example: blur, copy the edge

![](media/pad_blur_edge.png){.nostretch height=380}

- The frame repeats the edge pixel (40 → 40 40): close to the mirror, a little darker on the left, brighter on the right.

## Boundary example: edges, zeros

![](media/pad_edges_constant.png){.nostretch height=380}

- Inside: −40 and 40, the slope of the image. On the border: up to 440, a strong "edge" that is not in the image.
- The jump from the image to the zero frame looks like an edge.

## Boundary example: edges, mirror

![](media/pad_edges_reflect.png){.nostretch height=380}

- No false edge on top and bottom: every row is the same.
- Left and right: −80 and 80, the mirror bends the slope there.

## Boundary example: edges, copy the edge

![](media/pad_edges_edge.png){.nostretch height=380}

- The border continues the inside values (−40, 40): no false edge.
- Step by step, the three modes: [cross_correlation_padding_modes.html](https://nadavaharoni.github.io/Image-Processing-5787/demos/cross_correlation_padding_modes.html)

## 💡 Boundaries: other ideas

- Zeros, copy and mirror are guesses about what lies outside the image.
- Research goes further, e.g. padding that is **learned** from the data:
  C. Ning, H. Gan, M. Shen, T. Zhang, "Learning-based padding: From connectivity on data borders to data padding",
  *Engineering Applications of Artificial Intelligence* 121 (2023), [doi:10.1016/j.engappai.2023.106048](https://doi.org/10.1016/j.engappai.2023.106048).

## No Python loops: sliding_window_view

```python
from numpy.lib.stride_tricks import sliding_window_view

windows = sliding_window_view(img, kernel.shape)   # 4 x 4 image -> shape (2, 2, 3, 3)
out = np.sum(windows * kernel, axis=(2, 3))         # (2, 2, 3, 3) * (3, 3): broadcasting
```

- `windows[r, c]` is the 3 × 3 window at `(r, c)`. No copying: the windows are views into `img`.
- `windows * kernel` multiplies every window by the kernel; the sum over the last two axes gives the output.
- Same result as the loop.

## Kernels: blur

$$
\text{box} = \frac19 \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}
\qquad
\text{Gaussian } 3 \times 3 = \frac1{16} \begin{bmatrix} 1 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 1 \end{bmatrix}
$$

![](media/conv_kernels_blur.png){.nostretch height=190}

- Box: the average of the 9 pixels. Gaussian: the center counts more than its neighbors.
- A bigger kernel blurs more (15 × 15 on the right).

## Gaussian 5 × 5

$$
\frac{1}{256}
\begin{bmatrix}
1 & 4 & 6 & 4 & 1 \\
4 & 16 & 24 & 16 & 4 \\
6 & 24 & 36 & 24 & 6 \\
4 & 16 & 24 & 16 & 4 \\
1 & 4 & 6 & 4 & 1
\end{bmatrix}
$$

- The center counts most (36), the corners least (1).
- The weights add up to 256, so we divide by 256: the brightness stays the same.
- A 5 × 5 kernel costs 25 multiplications per pixel; 3 × 3 costs 9.

## Blur: step by step

![](media/kstep_blur.png){.nostretch height=330}

- Each output pixel is the average of its 3 × 3 window: the bright line spreads to its neighbors.

## Kernels: sharpen

$$
\text{sharpen} = \begin{bmatrix} 0 & -1 & 0 \\ -1 & 5 & -1 \\ 0 & -1 & 0 \end{bmatrix}
$$

![](media/conv_kernels_sharpen.png){.nostretch height=190}

- The pixel plus its difference from its 4 neighbors: edges get stronger.
- The weights add up to 1: the brightness stays the same.
- Color image: each channel (B, G, R) is sharpened separately.

## Sharpen: step by step

![](media/kstep_sharpen.png){.nostretch height=330}

- The line gets brighter (350) and its neighbors darker (−50): more contrast at the edge.
- Below 0 or above 255: shown as black or white. To save it: `np.clip(out, 0, 255).astype(np.uint8)`.

## Kernels: edges

$$
\begin{bmatrix} 0 & -1 & 0 \\ -1 & 4 & -1 \\ 0 & -1 & 0 \end{bmatrix}
\qquad
\begin{bmatrix} -1 & -1 & -1 \\ -1 & 8 & -1 \\ -1 & -1 & -1 \end{bmatrix}
$$

![](media/conv_kernels_edges.png){.nostretch height=225}

- The weights add up to 0: a flat area gives 0, an edge a large positive or negative value.
- Here the result goes from −389 to +408. Shown with 0 as gray: `vmin=-120, vmax=120`.

## Edges: step by step

![](media/kstep_edges.png){.nostretch height=330}

- The line gives +200, its neighbors −100: negative numbers.
- To show them: 0 is gray, negative is darker, positive is brighter.

## Sobel kernels

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix}
\qquad
G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

- `Gx`: the right column minus the left column. Large where the image changes from left to right: **vertical** edges.
- `Gy`: the bottom row minus the top row: **horizontal** edges.
- The middle row (or column) counts twice: a difference, smoothed a little.
- On a dark → bright step (0 → 100), `Gx` gives `400` on the edge and `0` elsewhere.

## Sobel Gx: a line

![](media/kstep_sobel_x.png){.nostretch height=330}

- Left of the line it gets brighter to the right: +400. Right of the line it gets darker: −400.
- On the line itself, left and right are equal: 0.

## Sobel Gx: one edge

![](media/kstep_sobel_x_edge.png){.nostretch height=330}

- Dark on the left, bright on the right: one edge, so only positive values (white).
- The edge shows in two output columns: both windows next to the edge see it.
- Far from the edge (only 150 in the window): 0.

## Sobel Gx: one edge, going down

![](media/kstep_sobel_x_down.png){.nostretch height=330}

- Bright on the left, dark on the right: it gets darker to the right, so only negative values (black).
- The same edge as before, the other way around: the same numbers with the opposite sign.

## Sobel Gy: a line

![](media/kstep_sobel_y.png){.nostretch height=330}

- `Gy` is `Gx` turned on its side: the bottom row minus the top row.
- Above the line it gets brighter downward: +400. Below the line it gets darker: −400.

## Sobel Gy: one edge

![](media/kstep_sobel_y_edge.png){.nostretch height=330}

- Dark on top, bright below: only positive values, in two output rows.
- `Gx` is 0 here: there is no change from left to right.

## Sobel Gy: one edge, going down

![](media/kstep_sobel_y_down.png){.nostretch height=330}

- Bright on top, dark below: it gets darker downward, so only negative values (black).

## Sobel: sign and magnitude

![](media/sobel_disk.png){.nostretch height=300}

- `gx > 0` where it gets brighter to the right, `gx < 0` where it gets darker: both are edges.
- The edge strength in any direction: the **magnitude** $G = \sqrt{G_x^2 + G_y^2}$.

## Sobel: an image

![](media/sobel_image.png){.nostretch height=470}

## Sobel: in code

```python
gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0)     # dx = 1: the Gx kernel
gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1)     # dy = 1: the Gy kernel
mag = np.hypot(gx, gy)                     # sqrt(gx**2 + gy**2)
plt.imshow(mag, cmap="gray")
```

- `cv2.CV_64F`: the output type, `float64`. On the flower (half size) `gx` goes from −707 to 745.
- The same as `cv2.filter2D(gray.astype(np.float64), -1, Gx)`.

## Sobel: why float?

![](media/sobel_uint8.png){.nostretch height=340}

- `cv2.filter2D(gray, -1, Gx)` with a `uint8` image gives a `uint8` result: negative values become 0 (saturation).
- Half of the edges disappear. Compute in `float`, then show `np.abs(gx)` or the magnitude.

## Sobel: edges in a color image

![](media/sobel_color.png){.nostretch height=260}

- Usually we run Sobel on the gray image: most edges change the brightness.
- Not here: red `(200, 0, 0)` and green `(0, 102, 0)` (RGB) both become gray 60, and the edge is lost.
- The channels still have it: R drops from 200 to 0, and G rises from 0 to 102.
- So: run Sobel on each channel, and keep the largest `|Gx|` at each pixel.

## Convolution in OpenCV

```python
img = img.astype(np.float64)
print(filter_loop(img, kernel))       # the 4 x 4 example
print(cv2.filter2D(img, -1, kernel))  # -1: same type as img
```

```
[[-101. -101.]
 [  80.  107.]]
[[   7.    7.    7.    1.]
 [-101. -101. -101. -107.]
 [ 107.   80.  107.  101.]
 [ -10.   17.   -1.   -7.]]
```

- The same numbers in the middle. `filter2D` pads by itself (mirror), so its output is 4 × 4, like the image.
- Like our loop, `filter2D` does not rotate the kernel (cross-correlation).

## How fast?

A 3 × 3 kernel on a 400 × 300 gray image:

| | time |
|---|---|
| Python loop (`filter_loop`) | ~600 ms |
| `cv2.filter2D` | ~1 ms |

- About 600 times faster: the same story as the warp.

# An introduction to neural networks

# Learning from examples

## Who chooses the weights?

- So far, **we** chose the kernels for blur, sharpen and Sobel. Each kernel is a small table of weights.
- To blur or to find edges, we know which weights to use.
- To tell a cat from a dog? A sick patient from a healthy one? Nobody knows the weights.
- The new idea is to **learn** the weights from examples.

## Cleveland heart disease data

![](media/ni_table_cleveland.png){.nostretch width=92%}

- Each **row** is one patient, and each **column** is one feature. The last column is the **class**. [Click the table to zoom.]{.small}

## Cleveland heart disease

![](media/ni_cleveland.png){.nostretch height=390}

- This plot shows only **2** of the 13 features, age and maximum heart rate (`thalach`). Each point is one patient, and the color says whether the patient has heart disease.

## Wisconsin breast cancer data

![](media/ni_table_wisconsin.png){.nostretch width=100%}

- Each **row** is one tumor with 30 measurements. The class says whether it is malignant or benign. [Click the table to zoom.]{.small}

## Wisconsin breast cancer

![](media/ni_wisconsin.png){.nostretch height=430}

- This plot shows only **2** of the 30 features, texture and smoothness. Each point is one tumor. Is it benign or malignant?

## Data as a table

| sample | feature 1: texture | feature 2: smoothness | label y |
|---|---|---|---|
| 1 | 10.38 | 0.1184 | 1 (malignant) |
| 2 | 17.77 | 0.0847 | 1 (malignant) |
| 3 | 21.25 | 0.1096 | 1 (malignant) |
| ... | ... | ... | ... |

- Every **row** is one sample. Every **column** is one feature.
- The label **y** is the right answer, either 0 or 1.

## Real data has many more features

- The Cleveland data has 13 features, such as age, sex, blood pressure and cholesterol.
- The Wisconsin data has 30 features. A 28 × 28 image has 784 features.
- We start with **2**, because we can draw them. All the formulas stay the same with 784.

## Our goal

- Given a **new** patient, with no label, say which class it is.
- With 2 features, we want a **line** that separates the two colors as well as possible.
- With 3 features we need a plane, and with more features a "hyperplane".

## Three features: one more column

| sample | feature 1: texture | feature 2: smoothness | feature 3: mean radius | label y |
|---|---|---|---|---|
| 1 | 10.38 | 0.1184 | 17.99 | 1 (malignant) |
| 2 | 17.77 | 0.0847 | 20.57 | 1 (malignant) |
| 3 | 21.25 | 0.1096 | 19.69 | 1 (malignant) |
| ... | ... | ... | ... | ... |

- These are the same Wisconsin tumors, with one more measurement, the **mean radius**.
- With 2 features, a sample is a point $(x_1, x_2)$ on a **plane**.
- With 3 features, a sample is a point $(x_1, x_2, x_3)$ in **space**.

## Three features: points in space

```{=html}
<div style="display:flex; gap:24px; justify-content:center; align-items:flex-start">
  <canvas id="p3d-canvas" width="660" height="520" data-prevent-swipe
          style="cursor:grab; touch-action:none; border:1px solid #c8d3e6"></canvas>
  <div style="font-size:0.6em; width:300px; text-align:left">
    <p><b>Drag</b> to rotate.</p>
    <p><span style="color:#4477aa">●</span> benign (0)<br><span style="color:#ee6655">●</span> malignant (1)</p>
    <p><button id="p3d-top" style="font-size:1em">From above: 2 features</button></p>
    <p><button id="p3d-space" style="font-size:1em">3D view</button></p>
    <p><button id="p3d-plane" style="font-size:1em">Show plane</button></p>
    <p><button id="p3d-side" style="font-size:1em">Look along the plane</button></p>
    <p style="color:#666">Each feature is standardized: subtract its mean, divide by its standard deviation.</p>
  </div>
</div>
<script src="media/nn_3d_data.js"></script>
<script>
(function () {
  const c = document.getElementById("p3d-canvas"), g = c.getContext("2d");
  const W = c.width, H = c.height, P = NN3D.points, w = NN3D.w, b = NN3D.b;
  const lo = [0, 1, 2].map(k => Math.min(...P.map(p => p[k])));
  const hi = [0, 1, 2].map(k => Math.max(...P.map(p => p[k])));
  const mid = lo.map((v, k) => (v + hi[k]) / 2);
  const SCALE = 49;
  const dot = (a, d) => a[0] * d[0] + a[1] * d[1] + a[2] * d[2];
  const unit = a => a.map(v => v / Math.hypot(...a));
  const cross = (a, d) => [a[1] * d[2] - a[2] * d[1], a[2] * d[0] - a[0] * d[2], a[0] * d[1] - a[1] * d[0]];
  let yaw = 0, pitch = Math.PI / 2, plane = false, drag = null, timer = null;
  // screen right, screen up, and the direction toward the viewer, in data coordinates
  function axes() {
    const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    return [[cy, sy, 0], [-sy * sp, cy * sp, cp], [sy * cp, -cy * cp, sp]];
  }
  let right, up, toward;
  function project(p) {
    const d = p.map((v, k) => v - mid[k]);
    return [W / 2 + SCALE * dot(d, right), H / 2 - SCALE * dot(d, up)];
  }
  function line(a, d, color, width) {
    g.strokeStyle = color; g.lineWidth = width; g.beginPath();
    g.moveTo(...project(a)); g.lineTo(...project(d)); g.stroke();
  }
  const corner = i => [0, 1, 2].map(k => (i >> k & 1) ? hi[k] : lo[k]);
  const edges = [];
  for (let i = 0; i < 8; i++) for (let k = 0; k < 3; k++) if (!(i >> k & 1)) edges.push([corner(i), corner(i | 1 << k)]);
  // the plane inside the box: where it crosses the box edges, ordered around the center
  const cut = [];
  for (const [a, d] of edges) {
    const za = dot(w, a) + b, zd = dot(w, d) + b;
    if (za * zd < 0) cut.push(a.map((v, k) => v + (d[k] - v) * za / (za - zd)));
  }
  const center = [0, 1, 2].map(k => cut.reduce((s, p) => s + p[k], 0) / cut.length);
  const e1 = unit(cut[0].map((v, k) => v - center[k])), e2 = unit(cross(w, e1));
  const angle = p => { const d = p.map((v, k) => v - center[k]); return Math.atan2(dot(d, e2), dot(d, e1)); };
  cut.sort((p, q) => angle(p) - angle(q));

  function points(list) {
    list.sort((p, q) => dot(p, toward) - dot(q, toward));
    for (const p of list) {
      g.fillStyle = p[3] ? "rgba(238,102,85,0.8)" : "rgba(68,119,170,0.8)";
      g.beginPath(); g.arc(...project(p), 3.5, 0, 7); g.fill();
    }
  }
  function draw() {
    [right, up, toward] = axes();
    g.clearRect(0, 0, W, H);
    for (const [a, d] of edges) line(a, d, "#ddd", 1);
    if (plane) {
      const near = Math.sign(dot(w, toward)) || 1;
      points(P.filter(p => (dot(w, p) + b) * near <= 0));   // behind the plane
      g.fillStyle = "rgba(120,120,120,0.35)"; g.strokeStyle = "#555"; g.lineWidth = 1.5;
      g.beginPath();
      cut.forEach((p, i) => i ? g.lineTo(...project(p)) : g.moveTo(...project(p)));
      g.closePath(); g.fill(); g.stroke();
      points(P.filter(p => (dot(w, p) + b) * near > 0));    // in front of it
    } else points(P.slice());
    g.font = "18px sans-serif"; g.textAlign = "center"; g.fillStyle = "#222";
    ["x1: texture", "x2: smoothness", "x3: mean radius"].forEach((name, k) => {
      const end = lo.map((v, j) => j === k ? hi[j] : v);
      line(lo, end, "#333", 2);
      const [x, y] = project(end.map((v, j) => j === k ? v + 0.45 : v));
      // an axis pointing at the viewer has no length on the screen: no label
      if (Math.abs(toward[k]) < 0.97) g.fillText(name, Math.max(65, Math.min(W - 65, x)), Math.max(18, Math.min(H - 6, y)));
    });
  }
  function turn(toYaw, toPitch) {
    clearInterval(timer);
    const y0 = yaw, p0 = pitch;
    const dy = Math.atan2(Math.sin(toYaw - y0), Math.cos(toYaw - y0));
    let n = 0;
    timer = setInterval(() => {
      const t = ++n / 30, s = t * t * (3 - 2 * t);
      yaw = y0 + dy * s; pitch = p0 + (toPitch - p0) * s; draw();
      if (n === 30) clearInterval(timer);
    }, 25);
  }
  c.addEventListener("pointerdown", e => { clearInterval(timer); drag = [e.clientX, e.clientY]; c.setPointerCapture(e.pointerId); });
  c.addEventListener("pointerup", () => drag = null);
  c.addEventListener("pointercancel", () => drag = null);
  c.addEventListener("pointermove", e => {
    if (!drag) return;
    yaw -= (e.clientX - drag[0]) * 0.01;
    pitch = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, pitch + (e.clientY - drag[1]) * 0.01));
    drag = [e.clientX, e.clientY];
    draw();
  });
  const button = (id, action) => {
    const el = document.getElementById(id);
    el.onclick = () => { action(el); el.blur(); };   // blur: the space key goes back to the slides
  };
  button("p3d-top", () => turn(0, Math.PI / 2));
  button("p3d-space", () => turn(0.6, 0.35));
  button("p3d-plane", el => { plane = !plane; el.textContent = plane ? "Hide plane" : "Show plane"; draw(); });
  // yaw at which the viewing direction lies inside the plane, at a small pitch
  button("p3d-side", () => {
    const pt = 0.1, r = Math.hypot(w[0], w[1]);
    turn(Math.atan2(w[1], w[0]) + Math.asin(Math.max(-1, Math.min(1, -w[2] * Math.sin(pt) / (r * Math.cos(pt))))), pt);
  });
  draw();
})();
</script>
```

## Three features: a separating plane

With 2 features, we separate with a **line**.

$$
w_1 x_1 + w_2 x_2 + b = 0
$$

With 3 features, we separate with a **plane**. One more feature needs one more weight.

$$
w_1 x_1 + w_2 x_2 + w_3 x_3 + b = 0
$$

- Put a point in the left side of the equation and call the result $z$.
- When $z > 0$, the point is on one side of the plane (malignant). When $z < 0$, it is on the other side (benign).
- **Choosing a plane = choosing four numbers.**

## A plane for our data

The computer found these four numbers from the 569 samples (we will see how):

$$
z = 1.64\,x_1 + 2.03\,x_2 + 4.92\,x_3 - 1.00
$$

Sample 1, after standardization: $x = (-2.07,\; 1.57,\; 1.10)$

$$
z = 1.64 \cdot (-2.07) + 2.03 \cdot 1.57 + 4.92 \cdot 1.10 - 1.00 \approx 4.2
$$

- Since $z > 0$, the plane says **malignant**, and the label of sample 1 is indeed malignant. ✔
- The largest weight is $w_3$, so the radius has the strongest influence on $z$.

## Two features or three?

| | boundary | correct | accuracy |
|---|---|---|---|
| 2 features: texture, smoothness | line | 437 of 569 | 76.8% |
| 3 features: + mean radius | plane | 531 of 569 | 93.3% |

- One more feature, and the two colors separate much better.
- To compare, always answering "benign" is right for 357 of 569 tumors (62.7%).

[Counted on the same 569 samples that were used to find the line and the plane.]{.small}

## More than three features

- With 1 feature, a sample is a number on a line.
- With 2 features, it is a point on a plane, and we separate with a **line**.
- With 3 features, it is a point in space, and we separate with a **plane**.
- With 4 features or more, we **cannot draw** it.

. . .

But we can still **compute** it: the formula just gets longer.

## A longer formula

| features | $z$ | the boundary $z = 0$ |
|---|---|---|
| 2 | $w_1 x_1 + w_2 x_2 + b$ | line |
| 3 | $w_1 x_1 + w_2 x_2 + w_3 x_3 + b$ | plane |
| $n$ | $w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b$ | **hyperplane** |

- A **hyperplane** is the name for the "plane" when there are more than 3 features.
- Every feature has its own weight. There is still one bias $b$.

## Thirty features, 784 features

| data | features | weights | correct |
|---|---|---|---|
| Wisconsin, all the measurements | 30 | 30 (and $b$) | 562 of 569 (98.8%) |
| A 28 × 28 image, one feature per pixel | 784 | 784 (and $b$) | |

The code is the same for any number of features.

```python
z = X @ w + b         # one z for every sample (every row of X)
malignant = z > 0
```

## Same scale for both features

![](media/ni_standardize.png){.nostretch height=340}

- Texture is around 20 and smoothness is around 0.1. These are very different scales.
- We bring both features to the same scale. This is called to **standardize** them.

## How to standardize

For each column (feature), we compute its mean $\mu$ and its standard deviation $s$ over all $N$ samples.

$$
\mu = \frac{1}{N} \sum_{i=1}^{N} x_i
\qquad
s = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (x_i - \mu)^2}
\qquad
x_i' = \frac{x_i - \mu}{s}
$$

In NumPy, `axis=0` computes a separate mean and standard deviation for every column.

```python
X = (X - X.mean(axis=0)) / X.std(axis=0)
```

## Standardizing our data

| | texture | smoothness |
|---|---|---|
| mean $\mu$ | 19.29 | 0.0964 |
| standard deviation $s$ | 4.30 | 0.0141 |

The first three samples, before and after standardizing:

| sample | texture | smoothness | $x_1$ | $x_2$ |
|---|---|---|---|---|
| 1 | 10.38 | 0.1184 | -2.07 | 1.57 |
| 2 | 17.77 | 0.0847 | -0.35 | -0.83 |
| 3 | 21.25 | 0.1096 | 0.46 | 0.94 |

$$
\text{Sample 1:} \quad x_1 = \frac{10.38 - 19.29}{4.30} = -2.07
\qquad
x_2 = \frac{0.1184 - 0.0964}{0.0141} = 1.57
$$

## Which line is best?

![](media/ni_guesses.png){.nostretch height=430}

- We can guess lines. We need a **number** that says how good a line is.

# A perceptron

## A line, written with weights

$$
z = w_1 x_1 + w_2 x_2 + b
$$

- $w_1$ and $w_2$ are the **weights**, and $b$ is the **bias**.
- The line is all the points where $z = 0$.
- On one side of the line $z > 0$, on the other $z < 0$.
- **Choosing a line = choosing three numbers.**

## Example: three points

::: {.columns}
::: {.column width="55%"}
![](media/ni_toy_line.png){.nostretch height=420}
:::
::: {.column width="45%"}
$w = (1, 2)$, $b = -4$

$$
z = x_1 + 2 x_2 - 4
$$

| point | z |
|---|---|
| P (4, 2) | 4 + 4 − 4 = **4** |
| Q (1, 1) | 1 + 2 − 4 = **−1** |
| R (2, 1) | 2 + 2 − 4 = **0** |
:::
:::

## What z tells us

::: {.columns}
::: {.column width="55%"}
![](media/ni_toy_line.png){.nostretch height=420}
:::
::: {.column width="45%"}
- The **sign** of z says on which side of the line the point is.
- The **size** of z grows with the distance from the line.
- P has $z = 4$ and is far from the line. Q has $z = -1$ and is close.
- Is z **the** distance? Let's check.
:::
:::

## One line, written twice

$$
x_1 + 2 x_2 - 4 = 0
\qquad\qquad
2 x_1 + 4 x_2 - 8 = 0
$$

- If we multiply **all three** numbers $w_1, w_2, b$ by 2, the same points still satisfy the equation. It is **the same line**.

| point | z with $w = (1, 2),\ b = -4$ | z with $w = (2, 4),\ b = -8$ |
|---|---|---|
| P (4, 2) | 4 | 8 |
| Q (1, 1) | −1 | −2 |

- The points did not move, but z doubled. So **z is not the distance**.

## What the weights say

![](media/ni_w_arrow.png){.nostretch height=340}

- When we draw $w$ as an arrow, it is **perpendicular** to the line. So $w$ sets the line's direction (slope).
- $(1, 2)$ and $(2, 4)$ point the same way, so they give the same slope. Then $b$ moves the line.

## Distance from the line

$$
\text{distance} = \frac{z}{\lVert w \rVert}
\qquad
\lVert w \rVert = \sqrt{w_1^2 + w_2^2}
$$

| point | $w = (1, 2)$: $\lVert w \rVert = 2.24$ | $w = (2, 4)$: $\lVert w \rVert = 4.47$ |
|---|---|---|
| P | 4 / 2.24 = **1.79** | 8 / 4.47 = **1.79** |
| Q | −1 / 2.24 = **−0.45** | −2 / 4.47 = **−0.45** |

- Now both ways give the same answer. The sign still tells the side.

## Writing the multiplication as a dot product

$$
z =
\begin{bmatrix} x_1 & x_2 \end{bmatrix}
\begin{bmatrix} w_1 \\ w_2 \end{bmatrix}
+ b
\qquad
\text{P:}\;
\begin{bmatrix} 4 & 2 \end{bmatrix}
\begin{bmatrix} 1 \\ 2 \end{bmatrix}
- 4 = 4
$$

- We multiply a **row** of features by a **column** of weights. The result is a single number (a scalar).

[*Side note: convolution does the same thing in each step. It multiplies matching numbers and adds them.*]{.small}

```python
z = x @ w + b      # x: shape (2,), w: shape (2,)
```

## From z to a number between 0 and 1

- $z$ can be any number: $-1000$, $0.3$, $57$.
- We want a **probability**: how sure are we that the class is 1?
- Far on the positive side → close to 1. Far on the negative side → close to 0. On the line → 0.5.

## Sigmoid function

$$
\sigma(z) = \frac{1}{1 + e^{-z}}
$$

![](media/ni_sigmoid.png){.nostretch height=330}

- Always between 0 and 1. $\sigma(0) = 0.5$. Also called the **logistic** function.

## A perceptron

A perceptron combines a **dot product** (plus the bias $b$) with the **sigmoid function**.

![](media/ni_perceptron.png){.nostretch height=240}

$$
\hat{y} = \sigma(w_1 x_1 + w_2 x_2 + b)
$$

- $\hat{y}$ ("y hat") is the **predicted** probability of class 1.
- If $\hat{y} > 0.5$, we predict class 1, and otherwise class 0.

## A perceptron on our three points

| point | z | $\hat{y} = \sigma(z)$ | predicted class |
|---|---|---|---|
| P (4, 2) | 4 | 0.98 | 1, very sure |
| Q (1, 1) | −1 | 0.27 | 0, quite sure |
| R (2, 1) | 0 | 0.50 | cannot tell |

## Same line, more sure

| point | $w = (1, 2),\ b = -4$ | $w = (2, 4),\ b = -8$ |
|---|---|---|
| P: $\sigma(z)$ | $\sigma(4) = 0.982$ | $\sigma(8) = 0.9997$ |
| Q: $\sigma(z)$ | $\sigma(-1) = 0.27$ | $\sigma(-2) = 0.12$ |

- The sigmoid gets $z$, not the distance.
- So the size of $w$ says **how sure** we are at a given distance. Learning chooses it too.

## How wrong are we? The loss

- For every sample we have the true label $y$ (0 or 1), and our prediction $\hat{y}$.
- The **loss** is one number. It is small when the prediction is good and large when it is bad.
- If $y = 1$, we want $\hat{y}$ near 1, and the loss is $-\log \hat{y}$.
- If $y = 0$, we want $\hat{y}$ near 0, and the loss is $-\log (1 - \hat{y})$.

## Two loss curves

![](media/ni_logloss.png){.nostretch height=330}

- When we are sure and right, the loss is near 0. When we are sure and **wrong**, the loss is very large.

## One formula for both cases

$$
L = - y \log \hat{y} \; - \; (1 - y) \log (1 - \hat{y})
$$

- When $y = 1$, the second part is multiplied by 0.
- When $y = 0$, the first part is multiplied by 0.
- No `if` is needed. This formula is called **binary cross-entropy**.

## Loss examples

| point | true y | $\hat{y}$ | loss | |
|---|---|---|---|---|
| P | 1 | 0.98 | −log 0.98 = **0.02** | right and sure |
| Q | 0 | 0.27 | −log 0.73 = **0.31** | right, less sure |
| R | 1 | 0.50 | −log 0.50 = **0.69** | a coin toss |
| P, if its label were 0 | 0 | 0.98 | −log 0.02 = **4.02** | sure and wrong |

- ($\log$ is the natural logarithm, as `np.log`.)

# How does it learn?

## One sample is not enough

- It is easy to move a line so that **one** point is right.
- But the same line may be wrong for hundreds of others.
- A good line is good for **all** the samples together.

## Loss of a line (the mean)

$$
L = \frac{L_1 + L_2 + \dots + L_N}{N}
$$

- Compute the loss of each sample, and take the average.
- Our three points: $(0.02 + 0.31 + 0.69) / 3 = 0.34$.
- **One line → one number.** Now we can compare lines.

## Two lines, two losses

![](media/ni_two_lines.png){.nostretch height=345}

- Each thin or thick segment is the distance of a point from the line. The circled points are on the wrong side.
- Both lines have 6 wrong points, but line A has the smaller mean loss. Its wrong points are closer to the line.

## Learning loop

1. **Guess** a line by choosing any $w_1, w_2, b$.
2. Compute $\hat{y}$ for **all** the samples.
3. Compute the loss of each sample, and take the **mean**.
4. Change $w_1, w_2, b$ a little, so that the mean loss gets **smaller**.
5. Go back to step 2, until the loss stops getting smaller.

## But which way should we move?

- We could try random changes, and keep the good ones. Very slow.
- With 100,000 weights this is hopeless.
- A better way is to find out, for each weight, whether **increasing** it makes the loss go up or down, and how fast.

## A curve for one weight

![](media/ni_gd1d.png){.nostretch height=330}

- Suppose there is only one weight. The loss is a curve. We want its lowest point.
- We cannot see the whole curve. We only know the **slope** where we stand. Step downhill.

## A surface for two weights

- With two weights, the loss is a **surface**, like a landscape with hills and valleys.
- Learning = walking down to the bottom of a valley, in the fog.
- To practice, we use a surface that we can draw.

$$
z = \sin x + \sin y
$$

## Surface z = sin x + sin y

![](media/ni_surface.png){.nostretch height=400}

- Many hills and many valleys. Two ways to draw the same thing.

## Gradient

![](media/ni_arrows.png){.nostretch height=350}

- The **gradient** is a vector with one number per variable. It points **uphill**, and its length is the steepness.
- The arrows show **minus** the gradient, which is the way down.

## Gradient descent

$$
\mathbf{w} \leftarrow \mathbf{w} - \eta \, \mathbf{g}
$$

- $\mathbf{g}$ is the gradient. $\eta$ ("eta") is the **learning rate**, which sets the size of the step.
- Steep slope → large step. Near the bottom the slope is flat → small steps.
- We do not compute gradients by hand. The library does it.

## Learning rate with one weight

![](media/ni_rates1d.png){.nostretch height=330}

- A rate that is too small is very slow. With a rate that is too large, we jump over the valley and may move away from it.

## Learning rate with two variables

![](media/ni_rates.png){.nostretch height=380}

- All three runs start at the red point and take 30 steps, with different learning rates. The star shows where each one ended.

## Choosing a starting point

![](media/ni_starts.png){.nostretch height=380}

- With the same learning rate, three starting points lead to **different valleys**.
- Gradient descent finds a low point nearby, not necessarily the lowest one.

## Try it: gradient descent

```{=html}
<div style="display:flex; gap:24px; justify-content:center; align-items:flex-start">
  <canvas id="gd-canvas" width="440" height="440" style="cursor:crosshair"></canvas>
  <div style="font-size:0.7em; width:340px; text-align:left">
    <p>Click on the map to choose a starting point.<br>Dark = low.</p>
    <p>Learning rate:
      <select id="gd-rate" style="font-size:1em">
        <option>0.05</option><option>0.3</option><option selected>1</option><option>2</option><option>3.5</option>
      </select></p>
    <p><button id="gd-step" style="font-size:1em">One step</button>
       <button id="gd-run" style="font-size:1em">Run 30 steps</button></p>
    <p id="gd-out" style="font-family:monospace"></p>
  </div>
</div>
<script>
(function () {
  const c = document.getElementById("gd-canvas"), g = c.getContext("2d"), N = 440, R = 6;
  const back = g.createImageData(N, N);
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const x = i / N * 2 * R - R, y = R - j / N * 2 * R;
    const t = (Math.sin(x) + Math.sin(y) + 2) / 4, k = 4 * (j * N + i);
    back.data.set([40 + 210 * t * t, 10 + 220 * t, 90 + 80 * Math.sin(Math.PI * t) - 50 * t, 255], k);
  }
  let path = [[0.5, 1]], timer = null;
  const px = p => [(p[0] + R) / (2 * R) * N, (R - p[1]) / (2 * R) * N];
  function draw() {
    g.putImageData(back, 0, 0);
    g.strokeStyle = "white"; g.lineWidth = 2; g.beginPath();
    path.forEach((p, i) => i ? g.lineTo(...px(p)) : g.moveTo(...px(p)));
    g.stroke();
    path.forEach((p, i) => {
      g.fillStyle = i === 0 ? "red" : i === path.length - 1 ? "orange" : "white";
      g.beginPath(); g.arc(...px(p), i === 0 || i === path.length - 1 ? 6 : 3, 0, 7); g.fill();
    });
    const [x, y] = path[path.length - 1];
    document.getElementById("gd-out").innerHTML = "step " + (path.length - 1) + "<br>x = " + x.toFixed(2) +
      "<br>y = " + y.toFixed(2) + "<br>z = " + (Math.sin(x) + Math.sin(y)).toFixed(3);
  }
  function step() {
    const [x, y] = path[path.length - 1], r = +document.getElementById("gd-rate").value;
    path.push([x - r * Math.cos(x), y - r * Math.cos(y)]);
    draw();
  }
  c.addEventListener("click", e => {
    clearInterval(timer);
    const b = c.getBoundingClientRect();
    path = [[(e.clientX - b.left) / b.width * 2 * R - R, R - (e.clientY - b.top) / b.height * 2 * R]];
    draw();
  });
  document.getElementById("gd-step").onclick = () => { clearInterval(timer); step(); };
  document.getElementById("gd-run").onclick = () => {
    clearInterval(timer);
    let n = 0;
    timer = setInterval(() => { step(); if (++n >= 30) clearInterval(timer); }, 200);
  };
  draw();
})();
</script>
```

## Learning loop in code

```python
w = np.array([-1.0, 1.0])            # a first guess
b = 1.0

for step in range(1000):
    total = 0
    for x, y in zip(X, Y):           # all the samples
        y_hat = sigmoid(x @ w + b)
        total += -y * np.log(y_hat) - (1 - y) * np.log(1 - y_hat)
    loss = total / len(X)            # the mean

    dw, db = compute_gradients(X, Y, w, b)    # which way to move?
    w -= LEARNING_RATE * dw                   # move a little
    b -= LEARNING_RATE * db
```

## Back to our data: the line moves

![](media/ni_epochs.png){.nostretch height=420}

- Start from a bad guess. Every step moves the line a little. Learning rate 0.5, all 569 tumors in every step.

## Watching the loss go down

![](media/ni_loss_curve.png){.nostretch height=250}

- The loss goes down fast at first, then slower, and then it almost stops changing. At that point we are done.
- We get $w = (1.23, 1.10)$ and $b = -0.74$, which is correct on 77% of the tumors.
- It is not 100% because the two colors overlap. With all 30 features it is much better.

## Using only some samples in each step

- With 60,000 images, or millions, one step over **all** of them is slow.
- Instead, each step can take a small random group of samples, called a **batch** (for example 64 samples).
- The mean loss of the batch is a good estimate of the mean loss of all.
- One pass over all the samples is called an **epoch**.

## Batches are noisier, but work

![](media/ni_batches.png){.nostretch height=330}

- Each step is much cheaper (16 samples instead of 569), and the loss goes down almost the same way.
- This method is called **stochastic** gradient descent (stochastic means random).

# Many samples: a matrix

## Back to the heart disease data

![](media/ni_table_cleveland.png){.nostretch width=92%}

- A **sample** is one patient, which is one row. A **feature** is one thing we measured, which is one column. [Click the table to zoom.]{.small}

## Patients as a matrix

::: {style="font-size: 0.75em"}
$$
X =
\begin{bmatrix}
58 & 0 & 2 & 142 & 228 & 0 & 2 & 135 & 0 & 3.1 & 2 & 0 & 3 \\
53 & 1 & 1 & 130 & 228 & 1 & 2 & 124 & 1 & 0.4 & 2 & 2 & 3 \\
60 & 1 & 3 & 142 & 230 & 0 & 0 & 140 & 1 & 0.1 & 3 & 0 & 7 \\
\vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots & \vdots
\end{bmatrix}
\qquad
\mathbf{y} =
\begin{bmatrix} 0 \\ 1 \\ 1 \\ \vdots \end{bmatrix}
$$
:::

- The first row of $X$ is the first patient, 58 years old. The first column is the age of all the patients.
- The class is **not** a column of $X$. It goes into $\mathbf{y}$, where 1 means heart disease.
- With 303 patients and 13 features, $X$ is $303 \times 13$, $\mathbf{y}$ has 303 numbers and $\mathbf{w}$ has 13 weights.

## Each sample is a row

$$
X =
\begin{bmatrix}
4 & 2 \\
1 & 1 \\
2 & 1
\end{bmatrix}
\quad
\begin{matrix}
\leftarrow \text{P} \\
\leftarrow \text{Q} \\
\leftarrow \text{R}
\end{matrix}
$$

- $X$ has a row for every sample and a column for every feature, so its shape is $N \times n$.
- To compute by hand, we go back to our three points, with 3 samples and 2 features.

## One multiplication, all the z's

$$
\mathbf{z} = X \mathbf{w} + b =
\begin{bmatrix}
4 & 2 \\
1 & 1 \\
2 & 1
\end{bmatrix}
\begin{bmatrix} 1 \\ 2 \end{bmatrix}
- 4 =
\begin{bmatrix}
4 \cdot 1 + 2 \cdot 2 - 4 \\
1 \cdot 1 + 1 \cdot 2 - 4 \\
2 \cdot 1 + 1 \cdot 2 - 4
\end{bmatrix}
=
\begin{bmatrix} 4 \\ -1 \\ 0 \end{bmatrix}
$$

- The shapes are $(3 \times 2) \cdot (2 \times 1) = 3 \times 1$, which gives one $z$ per sample.

## Then sigmoid and loss, element by element

$$
\mathbf{z} = \begin{bmatrix} 4 \\ -1 \\ 0 \end{bmatrix}
\quad
\hat{\mathbf{y}} = \sigma(\mathbf{z}) = \begin{bmatrix} 0.98 \\ 0.27 \\ 0.50 \end{bmatrix}
\quad
\mathbf{y} = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
\quad
\text{losses} = \begin{bmatrix} 0.02 \\ 0.31 \\ 0.69 \end{bmatrix}
$$

$$
L = \frac{1}{N} \sum_{i=1}^{N} L_i = \frac{0.02 + 0.31 + 0.69}{3} = 0.34
$$

This mean loss is the same number as before.

## NumPy without a loop

```python
y_hat = sigmoid(X @ w + b)                       # shape (N,)
losses = -Y * np.log(y_hat) - (1 - Y) * np.log(1 - y_hat)
loss = losses.mean()
```

- It replaces the inner `for` of the learning loop.
- The **learning is the same**, with the same loss, gradient and steps.
- The difference is speed, because NumPy (and a GPU) do the multiplications together.

# Multiple categories

::: {style="font-size: 3.5em; text-align: center;"}
🐶 🐱 🐭 🐟
:::

## Until now, yes or no

```{=html}
<table class="data-table">
<thead><tr class="groups"><th colspan="13">X (the features)</th><th class="y">y</th></tr><tr><th>age</th><th>sex</th><th>chest pain type</th><th>resting blood pressure</th><th>chole&shy;sterol</th><th>high blood sugar</th><th>resting ECG</th><th>maximum heart rate</th><th>exercise angina</th><th>ST depres&shy;sion</th><th>ST slope</th><th>vessels colored</th><th>thal</th><th class="y">heart disease?</th></tr></thead>
<tbody>
<tr><td>58</td><td>0</td><td>2</td><td>142</td><td>228</td><td>0</td><td>2</td><td>135</td><td>0</td><td>3.1</td><td>2</td><td>0</td><td>3</td><td class="y no">0 (no)</td></tr>
<tr><td>53</td><td>1</td><td>1</td><td>130</td><td>228</td><td>1</td><td>2</td><td>124</td><td>1</td><td>0.4</td><td>2</td><td>2</td><td>3</td><td class="y yes">1 (yes)</td></tr>
<tr><td>60</td><td>1</td><td>3</td><td>142</td><td>230</td><td>0</td><td>0</td><td>140</td><td>1</td><td>0.1</td><td>3</td><td>0</td><td>7</td><td class="y yes">1 (yes)</td></tr>
<tr><td>68</td><td>0</td><td>2</td><td>134</td><td>354</td><td>0</td><td>2</td><td>124</td><td>0</td><td>1</td><td>2</td><td>0</td><td>3</td><td class="y no">0 (no)</td></tr>
<tr><td>52</td><td>1</td><td>3</td><td>108</td><td>266</td><td>0</td><td>2</td><td>144</td><td>0</td><td>1</td><td>2</td><td>0</td><td>6</td><td class="y no">0 (no)</td></tr>
<tr><td>52</td><td>0</td><td>1</td><td>138</td><td>268</td><td>0</td><td>0</td><td>142</td><td>0</td><td>1.1</td><td>2</td><td>0</td><td>7</td><td class="y no">0 (no)</td></tr>
<tr><td>68</td><td>0</td><td>3</td><td>142</td><td>300</td><td>0</td><td>2</td><td>167</td><td>0</td><td>0.3</td><td>1</td><td>0</td><td>7</td><td class="y yes">1 (yes)</td></tr>
<tr><td>61</td><td>1</td><td>3</td><td>141</td><td>259</td><td>0</td><td>0</td><td>179</td><td>0</td><td>0</td><td>2</td><td>1</td><td>7</td><td class="y no">0 (no)</td></tr>
<tr><td>50</td><td>0</td><td>1</td><td>150</td><td>233</td><td>0</td><td>2</td><td>181</td><td>0</td><td>3.5</td><td>2</td><td>0</td><td>7</td><td class="y no">0 (no)</td></tr>
<tr><td>59</td><td>0</td><td>2</td><td>146</td><td>236</td><td>0</td><td>2</td><td>136</td><td>1</td><td>0.3</td><td>2</td><td>1</td><td>3</td><td class="y yes">1 (yes)</td></tr>
<tr><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td class="y">...</td></tr>
</tbody>
</table>
```

- Until now, every question had two possible answers, **yes or no**.
- So the label $y$ was a single number, 0 or 1.

## Identifying a category

- Many questions have more than two possible answers.
- Is this animal a 🐶 dog, a 🐱 cat, a 🐭 mouse or a 🐟 fish?
- Each possible answer is a **category**.
- Note: the words **class** and **label** are also used for categories.

## Example 1: three kinds of iris

```{=html}
<div class="photo-row">
<figure><img src="media/ni_iris_setosa.jpg" alt="Iris setosa"><figcaption>setosa</figcaption></figure>
<figure><img src="media/ni_iris_versicolor.jpg" alt="Iris versicolor"><figcaption>versicolor</figcaption></figure>
<figure><img src="media/ni_iris_virginica.jpg" alt="Iris virginica"><figcaption>virginica</figcaption></figure>
</div>
```

- The **iris** (in Hebrew, אִירוּס) is a flower with many species.
- The botanist Edgar Anderson measured 150 such flowers, 50 of each kind.
- He measured the length and width of the **petals** (עלי כותרת) and of the **sepals** (עלי גביע).
- These measurements are often enough to tell which kind a flower is.

[Cropped, from Wikimedia Commons: setosa by Radomil (CC BY-SA 3.0), versicolor by D. Langlois (CC BY-SA 3.0), virginica by F. Mayfield (CC BY-SA 2.0).]{.small}

## Example 1: measuring iris flowers

```{=html}
<table class="data-table">
<thead><tr class="groups"><th colspan="4">X (the features)</th><th class="y">y</th></tr><tr><th>sepal length</th><th>sepal width</th><th>petal length</th><th>petal width</th><th class="y">category</th></tr></thead>
<tbody>
<tr><td>5.1</td><td>3.5</td><td>1.4</td><td>0.2</td><td class="y">setosa</td></tr>
<tr><td>4.9</td><td>3.0</td><td>1.4</td><td>0.2</td><td class="y">setosa</td></tr>
<tr><td>4.7</td><td>3.2</td><td>1.3</td><td>0.2</td><td class="y">setosa</td></tr>
<tr><td>7.0</td><td>3.2</td><td>4.7</td><td>1.4</td><td class="y">versicolor</td></tr>
<tr><td>6.4</td><td>3.2</td><td>4.5</td><td>1.5</td><td class="y">versicolor</td></tr>
<tr><td>6.9</td><td>3.1</td><td>4.9</td><td>1.5</td><td class="y">versicolor</td></tr>
<tr><td>6.3</td><td>3.3</td><td>6.0</td><td>2.5</td><td class="y">virginica</td></tr>
<tr><td>5.8</td><td>2.7</td><td>5.1</td><td>1.9</td><td class="y">virginica</td></tr>
<tr><td>7.1</td><td>3.0</td><td>5.9</td><td>2.1</td><td class="y">virginica</td></tr>
<tr><td>...</td><td>...</td><td>...</td><td>...</td><td class="y">...</td></tr>
</tbody>
</table>
```

- These are iris flowers, measured in centimeters. The features $X$ are 4 numbers per flower.
- The column $y$ now holds one of **3 categories**.

## Example 1: flowers as points

![](media/ni_iris.png){.nostretch height=420}

- This plot shows 2 of the 4 features. Each color is one category.
- One line can separate only two sides, so it cannot give three answers.

## Example 2: recognizing digits

![](media/nn_digits.png){.nostretch height=280}

- Our goal is to look at an image of a handwritten digit and say which digit it is.
- There are **10 categories**, the digits 0 to 9.
- This data set is called MNIST. It has 70,000 images, each with its correct digit.

## Example 2: an image is a list of numbers

::: {.r-stack}
![](media/ni_pixels_1.png){.nostretch width=100%}

![](media/ni_pixels_2.png){.nostretch .fragment width=100%}
:::

- Each image has 28 × 28 gray pixels, and every pixel is one number.

## Example 2: one image is one row of X

$$
\text{image } (28 \times 28)
\;\rightarrow\;
\mathbf{x} = \begin{bmatrix} x_1 & x_2 & x_3 & \dots & x_{784} \end{bmatrix}
$$

- We write the rows of the image one after the other, in one long row.
- $28 \times 28 = 784$, so each image has **784 features**.

## Example 2: the digits table

```{=html}
<table class="data-table">
<thead><tr class="groups"><td></td><th colspan="17">X (the features)</th><th class="y">y</th></tr><tr><th>image</th><th>pixel 1</th><th>pixel 2</th><th>pixel 3</th><th>...</th><th>pixel 156</th><th>pixel 157</th><th>pixel 158</th><th>pixel 159</th><th>pixel 160</th><th>...</th><th>pixel 408</th><th>pixel 409</th><th>pixel 410</th><th>pixel 411</th><th>...</th><th>pixel 783</th><th>pixel 784</th><th class="y">category</th></tr></thead>
<tbody>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>...</td><td>18</td><td>126</td><td>136</td><td>175</td><td>26</td><td>...</td><td>253</td><td>253</td><td>119</td><td>25</td><td>...</td><td>0</td><td>0</td><td class="y">5</td></tr>
<tr><td>2</td><td>0</td><td>0</td><td>0</td><td>...</td><td>238</td><td>252</td><td>252</td><td>252</td><td>237</td><td>...</td><td>0</td><td>0</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td class="y">0</td></tr>
<tr><td>3</td><td>0</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>...</td><td>243</td><td>234</td><td>179</td><td>241</td><td>...</td><td>0</td><td>0</td><td class="y">4</td></tr>
<tr><td>4</td><td>0</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td>0</td><td>124</td><td>253</td><td>...</td><td>193</td><td>23</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td class="y">1</td></tr>
<tr><td>5</td><td>0</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>...</td><td>252</td><td>251</td><td>77</td><td>0</td><td>...</td><td>0</td><td>0</td><td class="y">9</td></tr>
<tr><td>6</td><td>0</td><td>0</td><td>0</td><td>...</td><td>13</td><td>25</td><td>100</td><td>122</td><td>7</td><td>...</td><td>255</td><td>253</td><td>253</td><td>228</td><td>...</td><td>0</td><td>0</td><td class="y">2</td></tr>
<tr><td>7</td><td>0</td><td>0</td><td>0</td><td>...</td><td>71</td><td>0</td><td>0</td><td>0</td><td>0</td><td>...</td><td>252</td><td>108</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td class="y">1</td></tr>
<tr><td>8</td><td>0</td><td>0</td><td>0</td><td>...</td><td>253</td><td>253</td><td>253</td><td>253</td><td>253</td><td>...</td><td>252</td><td>252</td><td>252</td><td>177</td><td>...</td><td>0</td><td>0</td><td class="y">3</td></tr>
<tr><td>9</td><td>0</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td>...</td><td>162</td><td>0</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td class="y">1</td></tr>
<tr><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td class="y">...</td></tr>
</tbody>
</table>
```

- It has the same structure as the heart disease table, with a row per sample and a column per feature.
- The pixels at the corners are usually black (0). The digit is in the middle pixels.

## One-hot vectors

To train, we convert every category into a vector that has one place for every category. It is **0 everywhere, except for a single 1**.

| category | dog | cat | mouse | fish |
|---|---|---|---|---|
| 🐶 dog | **1** | 0 | 0 | 0 |
| 🐱 cat | 0 | **1** | 0 | 0 |
| 🐭 mouse | 0 | 0 | **1** | 0 |
| 🐟 fish | 0 | 0 | 0 | **1** |

- This is called a **one-hot** vector, because exactly one place is "on".

## Turning y into a matrix

$$
\mathbf{y} =
\begin{bmatrix}
\text{cat} \\ \text{dog} \\ \text{fish} \\ \text{cat}
\end{bmatrix}
\quad\rightarrow\quad
Y =
\begin{bmatrix}
0 & 1 & 0 & 0 \\
1 & 0 & 0 & 0 \\
0 & 0 & 0 & 1 \\
0 & 1 & 0 & 0
\end{bmatrix}
$$

- The order of the columns is dog, cat, mouse, fish.
- $Y$ has a row for every sample and a column for every category.

## Example 1: one-hot vectors for the irises

```{=html}
<table class="data-table">
<thead><tr class="groups"><th colspan="4">X (the features)</th><th class="y" colspan="3">Y (one-hot)</th></tr><tr><th>sepal length</th><th>sepal width</th><th>petal length</th><th>petal width</th><th class="y">setosa</th><th class="y">versicolor</th><th class="y">virginica</th></tr></thead>
<tbody>
<tr><td>5.1</td><td>3.5</td><td>1.4</td><td>0.2</td><td class="y">1</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>4.9</td><td>3.0</td><td>1.4</td><td>0.2</td><td class="y">1</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>4.7</td><td>3.2</td><td>1.3</td><td>0.2</td><td class="y">1</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>7.0</td><td>3.2</td><td>4.7</td><td>1.4</td><td class="y">0</td><td class="y">1</td><td class="y">0</td></tr>
<tr><td>6.4</td><td>3.2</td><td>4.5</td><td>1.5</td><td class="y">0</td><td class="y">1</td><td class="y">0</td></tr>
<tr><td>6.9</td><td>3.1</td><td>4.9</td><td>1.5</td><td class="y">0</td><td class="y">1</td><td class="y">0</td></tr>
<tr><td>6.3</td><td>3.3</td><td>6.0</td><td>2.5</td><td class="y">0</td><td class="y">0</td><td class="y">1</td></tr>
<tr><td>5.8</td><td>2.7</td><td>5.1</td><td>1.9</td><td class="y">0</td><td class="y">0</td><td class="y">1</td></tr>
<tr><td>7.1</td><td>3.0</td><td>5.9</td><td>2.1</td><td class="y">0</td><td class="y">0</td><td class="y">1</td></tr>
<tr><td>...</td><td>...</td><td>...</td><td>...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td></tr>
</tbody>
</table>
```

- The features did not change. The single column $y$ became **3 columns**, one for each category.
- Every row has exactly one 1.

## Example 2: one-hot vectors for the digits

```{=html}
<table class="data-table">
<thead><tr class="groups"><td></td><th colspan="9">X (the features)</th><th class="y" colspan="10">Y (one-hot)</th></tr><tr><th>image</th><th>pixel 1</th><th>...</th><th>pixel 157</th><th>pixel 158</th><th>...</th><th>pixel 409</th><th>pixel 410</th><th>...</th><th>pixel 784</th><th class="y">0</th><th class="y">1</th><th class="y">2</th><th class="y">3</th><th class="y">4</th><th class="y">5</th><th class="y">6</th><th class="y">7</th><th class="y">8</th><th class="y">9</th></tr></thead>
<tbody>
<tr><td>1</td><td>0</td><td>...</td><td>126</td><td>136</td><td>...</td><td>253</td><td>119</td><td>...</td><td>0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">1</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>2</td><td>0</td><td>...</td><td>252</td><td>252</td><td>...</td><td>0</td><td>0</td><td>...</td><td>0</td><td class="y">1</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>3</td><td>0</td><td>...</td><td>0</td><td>0</td><td>...</td><td>234</td><td>179</td><td>...</td><td>0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">1</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>4</td><td>0</td><td>...</td><td>0</td><td>0</td><td>...</td><td>23</td><td>0</td><td>...</td><td>0</td><td class="y">0</td><td class="y">1</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>5</td><td>0</td><td>...</td><td>0</td><td>0</td><td>...</td><td>251</td><td>77</td><td>...</td><td>0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">1</td></tr>
<tr><td>6</td><td>0</td><td>...</td><td>25</td><td>100</td><td>...</td><td>253</td><td>253</td><td>...</td><td>0</td><td class="y">0</td><td class="y">0</td><td class="y">1</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>7</td><td>0</td><td>...</td><td>0</td><td>0</td><td>...</td><td>108</td><td>0</td><td>...</td><td>0</td><td class="y">0</td><td class="y">1</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>8</td><td>0</td><td>...</td><td>253</td><td>253</td><td>...</td><td>252</td><td>252</td><td>...</td><td>0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">1</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>9</td><td>0</td><td>...</td><td>0</td><td>0</td><td>...</td><td>0</td><td>0</td><td>...</td><td>0</td><td class="y">0</td><td class="y">1</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td><td class="y">0</td></tr>
<tr><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td>...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td><td class="y">...</td></tr>
</tbody>
</table>
```

- The single column $y$ became **10 columns**, one for each digit from 0 to 9.
- Every row has exactly one 1.

## Learning a matrix

![](media/ni_matrix_symbols.png){.nostretch width=82%}

- The input $\mathbf{x}$ is **one sample**, here one flower with 4 features.
- The matrix $W$ has a **row for every feature** and a **column for every category**. There is also a bias $\mathbf{b}$.
- The result $\mathbf{z}$ has one number for every category.
- **Learning** means finding the numbers in $W$ and $\mathbf{b}$.

## Example 2: learning a matrix for the digits

![](media/ni_matrix_digits.png){.nostretch width=100%}

- The input $\mathbf{x}$ is one image, written as a row of **784 pixels**.
- $W$ has a **row for every pixel** and a **column for every digit**.
- The result $\mathbf{z}$ has **10 numbers**, one for every digit.

## Choosing the category

![](media/ni_matrix_numbers.png){.nostretch width=82%}

- Each $z$ comes from one column of $W$, for example for versicolor:

$$
z_2 = 6.4 \cdot 0.5 + 3.2 \cdot (-0.3) + 4.5 \cdot (-0.2) + 1.5 \cdot (-0.9) + 2 = 1.99
$$

- The **largest $z$** gives the answer, here **versicolor**.

## Applying softmax

![](media/ni_matrix_softmax.png){.nostretch width=82%}

- In practice, we apply one more function to $\mathbf{z}$, called **softmax**.
- The results are **between 0 and 1**, and **their sum is 1**.
- The largest $z$ becomes the largest result.

## Computing softmax

$$
\text{softmax}(\mathbf{z})_k = \frac{e^{z_k}}{e^{z_1} + e^{z_2} + \dots + e^{z_m}}
$$

![](media/ni_softmax_steps.png){.nostretch width=100%}

$$
\text{versicolor:} \quad \frac{e^{1.99}}{e^{-2.26} + e^{1.99} + e^{0.27}} = \frac{7.32}{8.73} = 0.84
$$

## Softmax gives probabilities

$$
\text{softmax}(\mathbf{z})_k = \frac{e^{z_k}}{e^{z_1} + e^{z_2} + \dots + e^{z_m}}
$$

![](media/ni_softmax_steps.png){.nostretch width=100%}

- $e$ to any power is **positive**, so all the results are positive.
- We divide by the sum, so the results **add up to 1**.
- So we can read the results as **probabilities**. Here, versicolor gets 84%.

## Loss with multiple categories

![](media/ni_loss_onehot.png){.nostretch width=72%}

- We look only at the result of the **correct category**, where $\mathbf{y}$ is 1.
- The **loss** is minus the log of this number.
- If the flower were a virginica, the loss would be larger, $-\log(0.15) = 1.90$.

## Why minus log?

![](media/ni_minus_log.png){.nostretch width=100%}

- Between 0 and 1, the log is negative. The minus makes the loss **positive**.
- If the result is 1, the loss is **0**. There is nothing to improve.
- As the result gets close to 0, the loss becomes **very large**.

## From one sample to its loss

::: {.r-stack}
![](media/ni_matrix_process_1.png){.nostretch width=100%}

![](media/ni_matrix_process_2.png){.nostretch .fragment fragment-index=1 width=100%}
:::

- We do this for every sample, and compute the **mean loss**.

::: {.fragment fragment-index=1}
- **Learning** changes $W$ and $\mathbf{b}$ to make the mean loss smaller.
:::

## Many samples at once

::: {.r-stack}
![](media/ni_batch_1.png){.nostretch width=100%}

![](media/ni_batch_2.png){.nostretch .fragment fragment-index=1 width=100%}
:::

- We put three flowers one under the other, so $X$ has **a row for every sample**.
- $W$ and $\mathbf{b}$ are the same as before. $Z$ also has a row for every sample.

::: {.fragment fragment-index=1}
- Flower 2 is the one we already know. Its row in $X$ gives the same $\mathbf{z}$ as before.
:::

## Softmax on every row

![](media/ni_batch_softmax.png){.nostretch width=100%}

$$
P_{ij} = \frac{e^{Z_{ij}}}{\text{sum of row } i \text{ of } e^{Z}}
$$

- Every flower has **its own sum**, so every row of $P$ adds up to 1.
- The matrix is almost sure about flower 1, and much less sure about flower 3.

## Mean loss of all the samples

![](media/ni_batch_loss.png){.nostretch width=100%}

$$
L = \frac{0.01 + 0.17 + 0.45}{3} = 0.21
$$

- Flower 3 has the largest loss, because its result is the least sure.
- The **mean loss** is the number that learning makes smaller.

## Many samples in NumPy

```python
Z = X @ W + b                               # a row for every sample
E = np.exp(Z)
P = E / E.sum(axis=1, keepdims=True)        # softmax on every row

losses = -np.log((P * Y).sum(axis=1))       # the number where Y is 1
loss = losses.mean()
```

- There is **no loop** over the samples. Every line works on all the rows together.
- `axis=1` gives one sum for every row, and `keepdims=True` keeps it as a column, so each row is divided by its own sum.
- `P * Y` keeps only the number where $Y$ is 1, because all the others are multiplied by 0.

## Comparing P with Y

![](media/ni_grad_error.png){.nostretch width=88%}

- To learn, we need to know **which way** to change $W$ and $\mathbf{b}$. We start from $P - Y$.
- A number close to **0** means that the result is already good.
- For flower 3, versicolor is **too high** (0.36) and virginica is **too low** (−0.36).

## Gradient of W

![](media/ni_grad_matrix.png){.nostretch width=76%}

$$
\text{gradient of } W = \frac{1}{N} \, X^T (P - Y)
$$

- The formula comes from the **derivative** of the loss. We do not prove it here.
- $X^T$ is $X$ with its rows and columns swapped.

## Gradient of b

![](media/ni_grad_bias.png){.nostretch width=76%}

$$
\text{gradient of } \mathbf{b} = \frac{1}{N} \cdot \text{sum of the rows of } (P - Y)
$$

- For versicolor, (0.01 − 0.16 + 0.36) / 3 = **0.07**.
- $X$ does not appear here, because $\mathbf{b}$ is not multiplied by $X$.

## One step of gradient descent

![](media/ni_grad_step.png){.nostretch width=88%}

$$
W \leftarrow W - \eta \cdot \text{gradient of } W
\qquad
\mathbf{b} \leftarrow \mathbf{b} - \eta \cdot \text{gradient of } \mathbf{b}
$$

- Here the learning rate is $\eta = 0.05$. The versicolor weights go down and the virginica weights go up.
- After this one step, the mean loss goes down from **0.21 to 0.19**.

## Learning loop in NumPy

```python
W = np.zeros((4, 3))
b = np.zeros(3)
for step in range(2000):
    E = np.exp(X @ W + b)
    P = E / E.sum(axis=1, keepdims=True)
    W = W - 0.05 * X.T @ (P - Y) / len(X)
    b = b - 0.05 * (P - Y).mean(axis=0)
```

| steps, on all 150 flowers | 0 | 10 | 100 | 2,000 |
|---|---|---|---|---|
| mean loss | 1.10 | 0.83 | 0.45 | 0.13 |
| correct flowers | 50 | 100 | 139 | **148** |

- We start with zeros. The same step, repeated many times, **learns** $W$ and $\mathbf{b}$.

## Example 1: the result of learning

![](media/ni_iris_regions.png){.nostretch height=420}

- We ran the same loop on **two features** only, so that we can draw the result.
- The background color shows the largest $z$. **145 of 150** are correct.

## A layer

![](media/ni_matrix_layer.png){.nostretch width=82%}

- Multiplying by $W$ and adding $\mathbf{b}$ is called a **layer**.
- Numbers go in ($\mathbf{x}$) and numbers come out ($\mathbf{z}$).
- From now on we look at a layer as **one component**, and later we will connect several layers.

## Fully connected layer

![](media/ni_fully_connected.png){.nostretch width=76%}

- Books and papers call it a **fully connected layer**, and draw it like this.
- Every $x$ is connected to every $z$, and **every line is one number in $W$**.
- The orange lines are column 2 of $W$. The bias is usually not drawn.

## Parameters of a layer

The numbers that are learned, $W$ and $\mathbf{b}$, are called **parameters**.

| data | numbers in $W$ | numbers in $\mathbf{b}$ | parameters |
|---|---|---|---|
| iris flowers | 4 × 3 = 12 | 3 | **15** |
| digits | 784 × 10 = 7,840 | 10 | **7,850** |

- Every step of gradient descent changes **all** of them a little.

## Example 2: weights learned for the digits

![](media/nn_templates.png){.nostretch height=340}

- Each column of $W$ has 784 weights, so we can draw it as a 28 × 28 image.
- A bright pixel on **red** raises the $z$ of this digit, and on **blue** it lowers it.
- This one layer is correct on **92%** of new images.

# Deep learning

## Sometimes no line is enough

::: {.r-stack}
![](media/ni_ring_1.png){.nostretch height=415}

![](media/ni_ring_2.png){.nostretch .fragment fragment-index=1 height=415}

![](media/ni_ring_3.png){.nostretch .fragment fragment-index=2 height=415}

![](media/ni_ring_4.png){.nostretch .fragment fragment-index=3 height=415}
:::

- We want to separate the blue points from the red points.

::: {.fragment fragment-index=1}
- **No single line** is enough. Some red points stay on the blue side.
:::

## Idea: more than one layer

![](media/ni_two_layer_flow.png){.nostretch height=350 fig-align="center"}

- The output of the first layer is the **input of the second layer**.
- The columns of $Z_1$ are not categories. Only the last layer gives categories.
- We want two layers to separate **more complex shapes** than one layer can.

## Two matrices are really one

![](media/ni_collapse.png){.nostretch width=74% fig-align="center"}

$$
(\mathbf{x} W_1) W_2 = \mathbf{x} (W_1 W_2)
$$

- As in geometric transformations, two matrices **combine into one**.
- So two layers like this do **nothing more** than one layer.

## ReLU

![](media/nn_relu.png){.nostretch height=270 fig-align="center"}

$$
\text{ReLU}(z) = \max(0, z)
\qquad
\text{ReLU}([-3.2, \; -1.94, \; 1.54]) = [0, \; 0, \; 1.54]
$$

- **ReLU** replaces every negative number with 0, and keeps the others.
- No matrix can do this, so we put it **between** the two layers.

## Two layers with ReLU between them

![](media/ni_two_layer_flow_relu.png){.nostretch height=350 fig-align="center"}

- With ReLU, the two matrices **do not** combine into one.
- The first layer can have **as many columns as we want**, even more than the features.

## Terminology: neurons and hidden layers

![](media/ni_two_layer_flow_names.png){.nostretch height=350 fig-align="center"}

- One column of $W$, with its bias, is called a **neuron**. It gives one column of $Z$.
- All the layers except the last one are called **hidden layers**.
- ReLU is often considered **part of the neuron**.

## Several lines together

::: {.r-stack}
![](media/ni_three_lines_1.png){.nostretch width=88%}

![](media/ni_three_lines_2.png){.nostretch .fragment fragment-index=1 width=88%}
:::

- Every column, with its bias, gives **one line**. Three columns give three lines.

::: {.fragment fragment-index=1}
- Together, the three lines **close an area** around the blue points.
:::

## How is this different from the irises?

![](media/ni_iris_vs_lines.png){.nostretch width=74%}

| | irises | ring |
|---|---|---|
| One column gives | a **category** | a **line** |
| We compare its $z$ with | the other $z$'s, and take the largest | 0 |
| The lines | stop where they meet | cross and continue |
| The result is | the answer | the input of another layer |

## On which side of every line?

![](media/ni_relu_points.png){.nostretch width=100%}

- $Z_1$ is **negative** on the inner side of a line, and positive on the outer side.
- After ReLU, only the lines that a point is **outside** of give a number above 0.
- The blue point is inside all three lines, so its row in $H$ is **all zeros**.

## Second layer: blue or red

![](media/ni_second_layer.png){.nostretch width=100%}

- The second layer has **two columns**, blue and red. The largest wins.
- All zeros give blue. One large number is enough to give red.
- The two layers together give a **closed border** around the blue points.

## More neurons, more lines

![](media/ni_neurons.png){.nostretch width=100%}

- Every neuron in the **hidden layer** gives one line. More neurons give more lines.
- The border bends where it crosses the dashed lines.

## The shape does not have to be convex

![](media/ni_nonconvex.png){.nostretch height=390 fig-align="center"}

- A network with 8 hidden neurons **learned** this border from the data.

## Lines, planes and hyperplanes

- With 2 features every hidden neuron is a **line**.
- With 3 features it is a **plane**, and with more features it is a **hyperplane**.
- A digit image has 784 features. The idea is the same, but we cannot draw it.

# Layers and convolution

## Two layers for digits

784 → **128** → 10

$$
\mathbf{h} = \text{ReLU}(\mathbf{x} W_1 + \mathbf{b}_1) \qquad \mathbf{z} = \mathbf{h} W_2 + \mathbf{b}_2
$$

- A hidden layer of 128 neurons, then 10 neurons that read them.
- Parameters: $784 \times 128 + 128 = 100{,}480$, and $128 \times 10 + 10 = 1{,}290$.
- Correct on 97.5% of the test set (one layer: 92%).

## Shift the digit, lose the answer

![](media/nn_shift.png){.nostretch height=300}

- The same test digits, moved right and down. 2 pixels: the two-layer network drops from 97.5% to 49.5%.
- Each weight belongs to one pixel position. Moved ink lands on other weights.

## One kernel, everywhere

- An edge or a curve looks the same wherever it is in the image.
- So we learn **small kernels** (3 × 3) and slide each one over the whole image. This is the convolution of this course.
- We use the same 9 weights at every position, so a shifted digit gives a shifted result.
- This needs far fewer weights, 9 per kernel instead of 784 per neuron.

## One neuron that looks at a small window

$$
\text{image} =
\begin{bmatrix}
0 & 0 & 10 & 10 \\
0 & 0 & 10 & 10 \\
0 & 0 & 10 & 10 \\
0 & 0 & 0 & 0
\end{bmatrix}
\qquad
\text{kernel} =
\begin{bmatrix}
-1 & 0 & 1 \\
-2 & 0 & 2 \\
-1 & 0 & 1
\end{bmatrix}
$$

- This neuron has only **9** inputs, the pixels of one 3 × 3 window. Its 9 weights are the kernel.
- Top-left window: $10 \cdot 1 + 10 \cdot 2 + 10 \cdot 1 = 40$.

## The same neuron, at every position

$$
\text{image} * \text{kernel} =
\begin{bmatrix}
40 & 40 \\
30 & 30
\end{bmatrix}
$$

- This is exactly the convolution we learned, here with the Sobel kernel.
- The difference is that now the 9 weights are **learned**.

## Convolution is also a matrix

A 1D signal of 5 values and a kernel of 3 weights $(a, b, c)$:

$$
\begin{bmatrix} x_1 & x_2 & x_3 & x_4 & x_5 \end{bmatrix}
\begin{bmatrix}
a & 0 & 0 \\
b & a & 0 \\
c & b & a \\
0 & c & b \\
0 & 0 & c
\end{bmatrix}
=
\begin{bmatrix} z_1 & z_2 & z_3 \end{bmatrix}
$$

- A layer with many zeros, and the **same 3 weights** in every column.
- Fully connected would learn 15 weights. Convolution learns 3.

## A convolutional layer

![](media/nn_conv1.png){.nostretch height=300}

- 8 kernels of 3 × 3, all learned. Each gives one output image: a **channel**.
- Input 1 × 28 × 28 → output 8 × 28 × 28 (padding keeps the size). Then ReLU.
- There are $8 \times (3 \times 3 + 1) = 80$ parameters, with 9 weights and one bias per kernel.

## Max pooling

![](media/nn_pool.png){.nostretch height=240}

- We keep the largest value of each 2 × 2 block, so the width and the height become half.
- 8 × 28 × 28 becomes 8 × 14 × 14. Pooling has no parameters, so there is nothing to learn.
- The image gets smaller, so the next kernels see a larger part of the digit.

## A second convolutional layer

![](media/nn_kernel_8x3x3.svg){.nostretch height=320}

- Its input has 8 channels, so each kernel is 8 × 3 × 3. It reads all 8 channels and adds everything to **one** number.
- 16 kernels → 16 channels: 8 × 14 × 14 → 16 × 14 × 14.
- Parameters: $16 \times (8 \times 3 \times 3 + 1) = 1{,}168$.

## Putting the whole network together

![](media/nn_mnist_diagram.svg){.nostretch height=370}

- Convolution, ReLU and pooling twice; then two fully connected layers, as before.
- Flatten: the 16 × 7 × 7 numbers become one vector of 784.

## Inside the network

![](media/nn_shapes.png){.nostretch height=270}

- In each block there are more channels and smaller images. The network goes from pixels to questions like "is there a curve at the top left?".

## Shapes and parameters

| Layer | Input | Output | Parameters |
|---|---|---|---|
| Conv 1: 8 kernels 3 × 3 | 1 × 28 × 28 | 8 × 28 × 28 | 8 × (3·3·1 + 1) = 80 |
| MaxPool 2 × 2 | 8 × 28 × 28 | 8 × 14 × 14 | 0 |
| Conv 2: 16 kernels 3 × 3 | 8 × 14 × 14 | 16 × 14 × 14 | 16 × (3·3·8 + 1) = 1,168 |
| MaxPool 2 × 2 | 16 × 14 × 14 | 16 × 7 × 7 | 0 |
| Flatten | 16 × 7 × 7 | 784 | 0 |
| Fully connected | 784 | 128 | 784 · 128 + 128 = 100,480 |
| Fully connected | 128 | 10 | 128 · 10 + 10 = 1,290 |

- Convolution: kernels × (k · k · input channels + 1). Fully connected: inputs · outputs + outputs.
- 103,018 in all, 97% of them in the first fully connected layer.

## How far does a pixel see?

![](media/nn_receptive.png){.nostretch height=280}

- After one 3 × 3 convolution, each pixel depends on 3 × 3 input pixels. After two: 5 × 5. After three: 7 × 7.
- Pooling doubles it. Deep in the network, one pixel depends on most of the digit.

## In code (to read)

```python
self.block1 = nn.Sequential(
    nn.Conv2d(in_channels=1, out_channels=8,
              kernel_size=3, padding=1),        # 1 x 28 x 28 -> 8 x 28 x 28
    nn.ReLU(),
    nn.MaxPool2d(kernel_size=2, stride=2)       # -> 8 x 14 x 14
)
```

- Each line is one box of the diagram. PyTorch computes the gradients by itself.

## Result

- Correct on 98.7% of the 10,000 test digits: 128 mistakes.

![](media/nn_mistakes.png){.nostretch height=200}

- Some mistakes are hard for people too. The percentage: how sure the network was.

# Data augmentation

## More examples, for free

![](media/nn_augment.png){.nostretch height=230}

- During training, we change each image a little, at random. We rotate it by up to 10° and shift it by up to 3 pixels.
- These are the warps of the geometry section. Every epoch the network sees new versions.
- We only make changes that keep the label. A mirrored 2 is not a 2, but a mirrored cat is still a cat.

## Augmentation: result

![](media/nn_shift.png){.nostretch height=300}

- Trained with shifts, the same network keeps 98.4% at 2 pixels, and 83.7% at 4.
- The network and its number of parameters are the same. Only the training images changed.

## Training data and test data

- The test images are never used for learning: they show how the network does on **new** images.
- A network can memorize its training images and still fail on new ones: **overfitting**.
- More data (or augmentation) helps against it.

# After CNNs

## Bigger CNNs

- Color photos: the input has 3 channels (R, G, B), so the first kernels are 3 × 3 × 3.
- 2012, AlexNet: about 60 million parameters, 1.2 million photos of 1,000 kinds of objects. The start of deep learning in images.
- 2015, ResNet: up to 152 layers. Each block **adds** its result to its input, so very deep networks can still be trained.
- Same building blocks: convolution, ReLU, pooling, a few fully connected layers.

## Transformers: the image as patches

![](media/nn_patches.png){.nostretch height=300}

- Vision Transformer (ViT, 2020): cut the image into patches, turn each patch into a vector (a **token**), like words in a sentence.
- The same kind of network as in language models (ChatGPT and others).

## Attention

- A convolution mixes each pixel with its **fixed** neighbors, with **fixed** weights.
- **Attention:** each patch looks at **all** the other patches, and computes from their content how much to take from each one.
- So from the first layer, a patch of a petal can use a patch on the other side of the flower.
- Needs much more training data than a CNN. Today both are used: transformers in the largest models, CNNs where speed and small size matter (phones, cameras).

## Creating images: diffusion

![](media/nn_diffusion.png){.nostretch height=230}

- In training, we add noise to millions of images and teach a network to **remove a little noise**.
- To create an image, we start from pure noise and remove a little noise many times, until an image appears.
- A text description guides each step ("a sunflower by the sea"). The denoising network: first CNNs, now often transformers.

## Training and inference

| | Training | Inference |
|---|---|---|
| What happens | the weights change | the weights are fixed |
| Input | many labeled images, many times | one new image |
| Output | a file of weights | a digit |
| Cost | minutes to weeks | milliseconds |

- The learned weights are saved to a file, and loaded later to classify new images.
- A **GPU** does thousands of multiplications at once, so training is much faster on it.

## What stays the same

- Weighted sums: a kernel, a neuron, an attention step.
- The weights are learned from examples, by gradient descent on a loss.
- Images are arrays of numbers, and the cost is in the multiplications: the reason for NumPy, and for GPUs.
