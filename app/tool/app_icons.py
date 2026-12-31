"""Makes every icon of the program from the Lion and Sun emblem
(tool/art/emblem.png) over the green, white and red
flag. Run from app/ (needs Pillow):

    python tool/app_icons.py
"""
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, '..')
CORE = os.path.join(APP, '..', 'core')
RES = os.path.join(APP, 'android', 'app', 'src', 'main', 'res')

EMBLEM = Image.open(os.path.join(HERE, 'art', 'emblem.png')).convert('RGBA')
EMBLEM = EMBLEM.crop(EMBLEM.getchannel('A').getbbox())
BANDS = [(0x23, 0x9F, 0x40), (255, 255, 255), (0xDA, 0, 0)]
DENSITY = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
ICO_SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]


def flag(w, h, white=0.6):
    """white: the middle band's share of the height."""
    img = Image.new('RGBA', (w, h))
    d = ImageDraw.Draw(img)
    edges = [0, (1 - white) / 2, (1 + white) / 2, 1]
    for i, c in enumerate(BANDS):
        d.rectangle([0, round(h * edges[i]), w, round(h * edges[i + 1])], fill=c + (255,))
    return img


def centered(canvas, share):
    """The emblem, its larger side share of the canvas's smaller side."""
    k = min(canvas.size) * share / max(EMBLEM.size)
    art = EMBLEM.resize((max(1, round(EMBLEM.width * k)), max(1, round(EMBLEM.height * k))), Image.LANCZOS)
    canvas.alpha_composite(art, ((canvas.width - art.width) // 2, (canvas.height - art.height) // 2))
    return canvas


def clear(size):
    return Image.new('RGBA', (size, size), (0, 0, 0, 0))


def rounded(img, radius):
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=radius, fill=255)
    out = Image.new('RGBA', img.size, (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def tile(body, size):
    """A rounded flag tile of body px in a size px square."""
    out = clear(size)
    face = rounded(centered(flag(body, body), 0.82), round(body * 0.2))
    out.alpha_composite(face, ((size - body) // 2,) * 2)
    return out


def save(img, *path):
    path = os.path.join(*path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, optimize=True)


def save_ico(path, big, sizes):
    images = [big.resize((n, n), Image.LANCZOS) for n in sizes]
    images[-1].save(path, format='ICO', sizes=[(n, n) for n in sizes], append_images=images[:-1])


def android():
    for dpi, k in DENSITY.items():
        folder = os.path.join(RES, 'mipmap-' + dpi)
        px = round(108 * k)
        # The launcher shows about the middle 72 of 108 dp.
        fg = centered(clear(px), 0.58)
        save(fg, folder, 'ic_launcher_foreground.png')
        save(flag(px, px, 0.4), folder, 'ic_launcher_background.png')
        mono = Image.new('RGBA', fg.size, (255, 255, 255, 0))
        mono.putalpha(fg.getchannel('A'))
        save(mono, folder, 'ic_launcher_monochrome.png')
        save(tile(round(48 * k), round(48 * k)), folder, 'ic_launcher.png')
    save(centered(flag(320, 180, 1 / 3), 0.75), RES, 'drawable-xhdpi', 'banner.png')


def desktop():
    mac = os.path.join(APP, 'macos', 'Runner', 'Assets.xcassets', 'AppIcon.appiconset')
    big = tile(824, 1024)
    for n in [16, 32, 64, 128, 256, 512, 1024]:
        save(big.resize((n, n), Image.LANCZOS), mac, 'app_icon_%d.png' % n)
    square = tile(512, 512)
    save_ico(os.path.join(APP, 'windows', 'runner', 'resources', 'app_icon.ico'), square, ICO_SIZES)
    save_ico(os.path.join(CORE, 'internal', 'desktop', 'appicon.ico'), square, ICO_SIZES)
    save(square.resize((192, 192), Image.LANCZOS), CORE, 'internal', 'service', 'web', 'icon.png')
    save(square.resize((256, 256), Image.LANCZOS), APP, 'linux', 'runner', 'resources', 'app_icon.png')
    save(square.resize((256, 256), Image.LANCZOS), APP, 'assets', 'logo.png')


# Tray: the flag tile with a state dot.
GOOD, BAD, SET, BUSY = (63, 225, 176), (226, 40, 80), (96, 165, 250), (226, 164, 0)


def tray_icon(dot=None, at=3):
    """at: which quarter position the dot takes along the bottom (0..3)."""
    img = tile(320, 320)
    if dot:
        d = ImageDraw.Draw(img)
        x, y, r = 65 + at * 63, 255, 58
        d.ellipse([x - r - 10, y - r - 10, x + r + 10, y + r + 10], fill=(39, 39, 41, 255))
        d.ellipse([x - r, y - r, x + r, y + r], fill=dot + (255,))
    return img.resize((80, 80), Image.LANCZOS)


def asleep(color):
    return tuple(round(c * 0.45 + 155 * 0.55) for c in color)


def tray():
    app = os.path.join(APP, 'assets', 'tray')
    icons = {'off': tray_icon(), 'on': tray_icon(GOOD), 'idle': tray_icon(GOOD), 'error': tray_icon(BAD)}
    for i in range(4):
        icons['busy%d' % (i + 1)] = tray_icon(BUSY, i)
    for name, big in icons.items():
        save_ico(os.path.join(app, name + '.ico'), big, [16, 20, 24, 32, 48, 64])
        save(big.resize((64, 64), Image.LANCZOS), app, name + '.png')
    folder = os.path.join(CORE, 'internal', 'desktop', 'tray')
    states = {'running': tray_icon(GOOD), 'set': tray_icon(SET), 'running-asleep': tray_icon(asleep(GOOD)),
              'set-asleep': tray_icon(asleep(SET)), 'waiting': tray_icon(BUSY, 0), 'error': tray_icon(BAD),
              'off': tray_icon()}
    for name, big in states.items():
        save_ico(os.path.join(folder, name + '.ico'), big, [16, 20, 24, 32, 48, 64])
        save(big.resize((32, 32), Image.LANCZOS), folder, name + '.png')


if __name__ == '__main__':
    android()
    desktop()
    tray()
