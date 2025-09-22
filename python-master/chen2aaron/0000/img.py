#!/usr/bin/env python
# -*- coding:utf-8 -*-


from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont


class AddNumToPic(object):

    """
        第 0000 题：将你的 QQ 头像（或者微博头像）右上角加上红色的数字，
        类似于微信未读信息数量那种提示效果。 类似于图中效果
    """
    def __init__(self):
        self.font = None
        self.img = None

    def open(self, img_path):
        self.img = Image.open(img_path)
        return True

    def set_font(self, font_path, size):
        self.font = ImageFont.truetype(font_path, size)
        return True

    def draw_text(self, str, color, ttf):
        xSize, ySize = self.img.size
        fontSize = min(xSize, ySize) // 11
        # Ensure position uses integer coordinates for PIL compatibility
        position = (int(0.9 * xSize), int(0.1 * ySize - fontSize))
        draw = ImageDraw.Draw(self.img)
        draw.text(position, str, fill=color, font=ttf)
        self.img.show()
        self.img.save(str + "number" + '.png')
        return True

import sys
import os

if __name__ == '__main__':
    # '4100' is an example notification count; replace or configure as needed
    pic.draw_text('4100', 'red', pic.font)
    pic.open('img.png')
    # Cross-platform font path detection
    if sys.platform.startswith('win'):
        font_path = "C:\\Windows\\Fonts\\Arial.ttf"
    elif sys.platform == "darwin":
        font_path = "/Library/Fonts/Arial.ttf"
    else:
        font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    if not os.path.exists(font_path):
        font_path = None  # fallback to default font
    if font_path:
        pic.set_font(font_path, 80)
    else:
        pic.font = ImageFont.load_default()
    pic.draw_text('4100', 'red', pic.font)
