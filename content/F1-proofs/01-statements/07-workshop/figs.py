"""The pictures of the workshop of F1 Chapter 1. Run: uv run tools/tales.py figs F1/01-07"""
from itertools import product

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both

TEXT = {
    "en": dict(titles=["Four tickets on the bench: rain, sun, flooded, dry", "A strip of paper with eight fields, seven of them crossed out", "Alice in the corridor of the train, before a row of doors"],
               tickets=["rain", "sun", "flooded", "dry"], back="on the back: ?", sign="If it rains, the left road is flooded.", letters="TF",
               folds=["fold 1", "fold 2", "fold 3"], stays="stays", key=["1:  t or p", "2:  if p then q", "3:  not q"], locked="locked", next="?"),
    "vi": dict(titles=["Bốn tấm vé trên bàn thợ: mưa, nắng, ngập, khô", "Một dải giấy có tám ô, bảy ô đã bị gạch", "Alice trong hành lang trên tàu, trước một dãy cửa"],
               tickets=["mưa", "nắng", "ngập", "khô"], back="mặt sau: ?", sign="Nếu trời mưa thì đường bên trái ngập nước.", letters="ĐS",
               folds=["gấp lần 1", "gấp lần 2", "gấp lần 3"], stays="còn lại", key=["1:  t hoặc p", "2:  nếu p thì q", "3:  không q"], locked="khóa", next="?"),
}
WATER, EARTH, WOOD, DARK = "#a9d0ea", "#e5cfa4", "#c9a36b", "#8a6236"


def sun(s, x, y, r=16):
    s.dot(x, y, "#ffc93c", r)
    for dx, dy in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7)):
        s.line(x + dx * (r + 5), y + dy * (r + 5), x + dx * (r + 13), y + dy * (r + 13), "#e0a100", 2.5)


def cloud(s, x, y):
    for dx, dy, r in ((-16, 4, 13), (0, -5, 17), (17, 3, 14)):
        s.dot(x + dx, y + dy, "#8d99a6", r)
    for dx in (-16, -4, 8, 20):
        s.line(x + dx, y + 22, x + dx - 6, y + 36, BLUE, 2.5)


def tickets(t, num):
    s = Sheet(700, 320)
    s.rect(0, 84, 700, 236, WOOD)
    for y in (142, 214, 280):
        s.line(0, y, 700, y, "#b98f55", 1.5)
    s.rect(150, 14, 400, 46, "#fff", INK, 2, r=4)
    s.text(350, 43, t["sign"], bold=True)
    for i, words in enumerate(t["tickets"]):
        x, y = 24 + i * 168, 112
        s.rect(x, y, 148, 178, "#fffdf4", INK, 2, r=10)
        for k in range(8):
            s.dot(x + 11 + k * 18, y + 148, GREY, 1.6)
        if i == 0:
            cloud(s, x + 74, y + 48)
        elif i == 1:
            sun(s, x + 74, y + 54, 18)
        else:
            s.rect(x + 18, y + 38, 112, 36, WATER if i == 2 else EARTH, "#7a9cb8" if i == 2 else "#b99a63", 1.5, r=4)
            for row in (0, 12) if i == 2 else ():
                s.path(f"M{x + 26} {y + 52 + row}" + "q6 -6 12 0t12 0" * 4, stroke=BLUE, width=2)
        s.text(x + 74, y + 122, words, bold=True, size=20)
        s.text(x + 74, y + 168, t["back"], size=14, italic=True)
    return s


def strip(t, num):
    s = Sheet(700, 316)
    x0, w, y = 60, 77, 58
    for k, name in enumerate("tpq"):
        s.text(34, y + 34 + k * 40, name, italic=True, bold=True, size=19)
    for i, (a, b, c) in enumerate(product((True, False), repeat=3)):
        x = x0 + i * w
        by = 1 if not (a or b) else 2 if b and not c else 3 if c else 0
        s.rect(x, y, w, 132, ORANGE if by else BLUE, INK, 1.5, opacity=.12 if by else .22)
        if by:
            s.line(x + 6, y + 126, x + w - 6, y + 6, "#f0b98a", 3)
        for k, v in enumerate((a, b, c)):
            s.text(x + w / 2, y + 34 + k * 40, t["letters"][0 if v else 1], bold=True, size=19)
        if by:
            s.dot(x + w / 2, y + 156, ORANGE, 13)
            s.text(x + w / 2, y + 162, by, "#fff", bold=True)
        else:
            s.rect(x + 2, y + 2, w - 4, 128, "none", BLUE, 4)
            s.text(x + w / 2, y + 162, t["stays"], bold=True)
    for level, places in enumerate(((4,), (2, 6), (1, 3, 5, 7))):
        for k in places:
            s.line(x0 + k * w, y - 6, x0 + k * w, y + 132, INK, (5, 3.5, 1.5)[level])
            s.text(x0 + k * w, y - 14, t["folds"][level], size=14)
    for k, words in enumerate(t["key"]):
        s.text(150 + k * 200, 276, words, bold=True)
    return s


def corridor(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 270, "#efe3c8")
    s.rect(0, 270, 700, 60, "#a65a4a")
    s.line(0, 270, 700, 270, INK, 2)
    s.rect(0, 0, 700, 26, DARK)
    # the bend: the corridor turns away at the right
    s.poly([(566, 26), (700, 78), (700, 238), (566, 270)], "#d9c79f", INK, 1.5)
    s.poly([(566, 270), (700, 238), (700, 270)], "#8c4a3c", INK, 1)
    s.poly([(596, 82), (636, 95), (636, 253), (596, 262)], WOOD, INK, 1.5)
    s.poly([(662, 103), (690, 112), (690, 241), (662, 247)], WOOD, INK, 1.5)
    s.text(616, 184, t["next"], bold=True, size=24)
    s.text(676, 186, t["next"], bold=True, size=22)
    for i in range(3):
        x = 40 + i * 172
        s.rect(x, 70, 108, 200, WOOD, INK, 2)
        s.rect(x + 18, 86, 72, 62, "#23304f", INK, 1.5, r=3)
        s.dot(x + 72, 102, "#f7e6b0", 6)
        s.text(x + 54, 56, num(i + 1), bold=True, size=18)
        s.line(x + 84, 190, x + 100, 190, INK, 4)
        s.rect(x + 14, 160, 58, 24, "#fff", INK, 1, r=3)
        s.text(x + 43, 177, t["locked"], size=14)
    s.add(person("alice", 528, 308, look=-1, arm=48))
    s.rect(0, 318, 700, 12, SAND, opacity=.35)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((tickets, strip, corridor), t["titles"], strict=True), 1):
        picture(t, num).save(f"{n:02d}", lang, title)


if __name__ == "__main__":
    both(draw, TEXT)
