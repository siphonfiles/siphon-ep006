"""Ep. 005 thumbnail options (CPU, from existing illustrations). The text completes the title, never repeats it.
No exchange logos. The case name (HYPERLIQUID) is plain text, so people who search the case recognise it.
Font: Anton (OFL), path in $ANTON (downloaded by thumbs-ep005.yml).
Usage: ANTON=/path/Anton-Regular.ttf python3 thumbnails/make_ep005_options.py
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "illustrations", "ep005", "img")
OUT = os.path.join(HERE, "ep005")
ANTON = os.environ.get("ANTON", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
W, H = 1280, 720
WHITE = (246, 244, 240)
COP = (238, 136, 72)
RED = (255, 79, 84)


def base(name, crop=None, gain=1.0, sat=1.0):
    im = Image.open(os.path.join(IMG, name + ".jpg")).convert("RGB")
    if crop:
        im = im.crop(crop)
    im = im.resize((W, H), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    g = a.mean(2, keepdims=True)
    a = (g + (a - g) * sat) * gain
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def side_shade(im, side="left", amount=0.8, width=0.62):
    x = np.linspace(0, 1, W)
    if side == "right":
        x = x[::-1]
    g = np.clip(1 - x / width, 0, 1) ** 1.3 * amount
    a = np.asarray(im).astype(np.float32) * (1 - g[None, :, None])
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def text_block(im, x, y, lines, anchor="la"):
    for text, size, col, dy in lines:
        f = ImageFont.truetype(ANTON, size)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + 4, y + dy + 6), text, font=f, fill=(0, 0, 0, 210), anchor=anchor)
        sh = sh.filter(ImageFilter.GaussianBlur(9))
        im.paste(sh, (0, 0), sh)
        ImageDraw.Draw(im).text((x, y + dy), text, font=f, fill=col, anchor=anchor)
    return im


def violet_screens(im):
    """Shift the greenish device screens of the Z-Image output to the episode's ultraviolet."""
    hsv = np.asarray(im.convert("HSV")).astype(np.float32)
    h = hsv[..., 0] * 360 / 255
    m = np.clip(1 - np.abs(h - 150) / 45, 0, 1) * np.clip((hsv[..., 1] - 40) / 60, 0, 1)
    hsv[..., 0] = (h * (1 - m) + 262 * m) * 255 / 360
    return Image.fromarray(hsv.clip(0, 255).astype(np.uint8), "HSV").convert("RGB")


def inset(name, x, y, scale=0.8, gain=1.5, sat=1.1, shade=0.6):
    """The picture set smaller and to the right on a blurred copy of itself: room for the words on the left."""
    full = base(name, gain=gain, sat=sat)
    bg = Image.blend(full.filter(ImageFilter.GaussianBlur(45)), Image.new("RGB", (W, H), (8, 11, 15)), 0.5)
    w, h = int(W * scale), int(H * scale)
    small = full.resize((w, h), Image.LANCZOS)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rectangle((70, 60, w - 70, h - 60), fill=255)
    bg.paste(small, (x, y), m.filter(ImageFilter.GaussianBlur(50)))
    return side_shade(bg, "left", shade, 0.5)


def save(im, name):
    os.makedirs(OUT, exist_ok=True)
    im.save(os.path.join(OUT, name), quality=93)
    print(name)


def main():
    # A: the counting machine showing 9,999,999 (the 15 withdrawals), picture set to the right
    im = inset("e2_counting_machine", 470, 110, scale=0.75, gain=1.35)
    text_block(im, 50, 40, [("HYPERLIQUID", 120, COP, 0), ("$150M OUT.", 175, WHITE, 140), ("15 \u00d7 $9,999,999", 92, RED, 345)])
    save(im, "ep005_thumb_A_150m_out_15x.jpg")
    # B: the blank nameplate (no name on the account)
    im = base("t2_blank_nameplate", gain=1.3, sat=1.05)
    im = side_shade(im, "right", 0.85, 0.55)
    text_block(im, W - 50, 60, [("HYPERLIQUID", 110, COP, 0), ("$80M IN.", 165, WHITE, 130), ("$150M OUT.", 165, WHITE, 310),
                                ("NO NAME.", 120, RED, 495)], "ra")
    save(im, "ep005_thumb_B_in_out_no_name.jpg")
    # C: the trader from behind, screens falling
    im = base("c3_trader_back", gain=1.25, sat=1.1)
    im = side_shade(im, "left", 0.9, 0.6)
    text_block(im, 50, 40, [("HYPERLIQUID", 110, COP, 0), ("SHORTED", 165, WHITE, 125), ("28 HOURS", 165, WHITE, 300),
                            ("BEFORE.", 125, RED, 480)])
    save(im, "ep005_thumb_C_shorted_28h_before.jpg")


if __name__ == "__main__":
    main()
