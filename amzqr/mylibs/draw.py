# -*- coding: utf-8 -*-

import os

from PIL import Image

from amzqr.mylibs.constant import PIXELS_PER_MODULE


def draw_qrcode(abspath, qrmatrix):
    unit_len = PIXELS_PER_MODULE
    size = len(qrmatrix) + 8
    # Draw one pixel per module, then scale up; the 4-module quiet zone scales with it.
    pic = Image.new("1", (size, size), "white")
    pixels = pic.load()
    for y, line in enumerate(qrmatrix, 4):
        for x, module in enumerate(line, 4):
            if module:
                pixels[x, y] = 0
    pic = pic.resize((size * unit_len, size * unit_len), Image.NEAREST)

    saving = os.path.join(abspath, "qrcode.png")
    pic.save(saving)
    return saving


def draw_a_black_unit(p, x, y, ul):
    for i in range(ul):
        for j in range(ul):
            p.putpixel((x + i, y + j), 0)
