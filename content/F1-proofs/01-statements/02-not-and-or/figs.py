"""The pictures of tale 1.2. Run: uv run tools/tales.py figs F1/01-02"""
from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CUPS, READINGS

TEXT = {
    "en": dict(
        titles=["The waiting room with the tea trolley, the door and the board above it", "The wires: two side by side, one with two gaps, and one that works the wrong way round, in its two cases",
                "Two, four and eight cases", "Four cups of tea and three ways to read the label", "Level scales, and the numbers that are not greater than b",
                "The map of tale 1.2"],
        card=["This guest", "has taken", "tea or cake."], tea="tea", cake="cake", door="to the platforms",
        wires=['"or"', '"and"', '"not"'], when=["one lamp is enough", "both lamps must burn", "dark lamp: it rings", "burning lamp: silent"],
        lamps=["1 lamp", "2 lamps", "3 lamps"], t="T", f="F", cases="cases", label="not milk and lemon", milk="milk", lemon="lemon", plain="plain",
        read=["not both", "no milk, and lemon", "neither"], a="Alice", o="Oliver", less="less than b", equal="equal", greater="greater than b", ng="not greater than b",
        parts="two statements p, q", boxes=["p and q", "p or q", "not p"], need=["both lamps", "at least one lamp", "turns the value"],
        table="truth table: all the cases", made=["not (p and q)|not both", "(not p) and (not q)|neither", "(p or q) and not (p and q)|one of the two, not both"]),
    "vi": dict(
        titles=["Phòng đợi với xe đẩy trà, cánh cửa và tấm bảng phía trên", "Các kiểu mắc dây: hai dây song song, một dây có hai chỗ hở, và một dây làm ngược trong cả hai trường hợp",
                "Hai, bốn và tám trường hợp", "Bốn tách trà và ba cách đọc mẩu giấy", "Chiếc cân thăng bằng, và những số không lớn hơn b",
                "Bản đồ của chuyện 1.2"],
        card=["Vị khách này", "đã dùng", "trà hoặc bánh."], tea="trà", cake="bánh", door="ra sân ga",
        wires=['"hoặc"', '"và"', '"không"'], when=["một đèn sáng là đủ", "cả hai đèn phải sáng", "đèn tắt: chuông reo", "đèn sáng: chuông im"],
        lamps=["1 đèn", "2 đèn", "3 đèn"], t="Đ", f="S", cases="trường hợp", label="không cho sữa và chanh", milk="sữa", lemon="chanh", plain="trà suông",
        read=["không phải cả hai", "không sữa, và có chanh", "không thứ nào cả"], a="Alice", o="Oliver", less="nhỏ hơn b", equal="bằng nhau", greater="lớn hơn b", ng="không lớn hơn b",
        parts="hai mệnh đề p, q", boxes=["p và q", "p hoặc q", "không p"], need=["cả hai đèn", "ít nhất một đèn", "lật giá trị"],
        table="bảng chân trị: đủ mọi trường hợp", made=["không (p và q)|không phải cả hai", "(không p) và (không q)|không thứ nào cả", "(p hoặc q) và không (p và q)|một trong hai, không phải cả hai"]),
}
WOOD, DARK, GREEN, GOLD = "#c9a36b", "#8a6236", "#2f6b4a", "#ffd34d"


def guard(x, y, s=1.0, look=1, arm=None):
    """Vernaxa: short, with a long green coat, a cap and a whistle on a string."""
    top = y - 112 * s
    return person(("officer", dict(h=112, coat=GREEN, hair="#5a3a22")), x, y, s, look, arm) + (
        f'<path d="M{x - 5 * look} {top + 34 * s} L{x + 3 * look} {top + 58 * s} L{x + 9 * look} {top + 35 * s}" fill="none" stroke="#fff" stroke-width="1.5"/>'
        f'<circle cx="{x + 3 * look}" cy="{top + 60 * s}" r="4" fill="#e3b23c"/>')


def lamp(s, x, y, on, r=11):
    s.dot(x, y, GOLD if on else "#6d6d6d", r)
    s.ring(x, y, r, r, INK, 1.5, dash="")
    if on:
        for dx, dy in ((-1, -1), (0, -1.35), (1, -1)):
            s.line(x + dx * (r + 2), y + dy * (r + 2), x + dx * (r + 8), y + dy * (r + 8), "#d39b00", 2)


def bell(s, x, y, on=True):
    s.path(f"M{x - 15} {y + 8}c3-4 4-8 4-14a11 11 0 0 1 22 0c0 6 1 10 4 14z", "#e3b23c" if on else "#ddd", INK, 1.5)
    s.dot(x, y + 11, INK, 3)
    if on:
        for k in (-1, 1):
            s.path(f"M{x + 20 * k} {y - 8}q{6 * k} 8 0 16", stroke=INK, width=1.5)


def cup(s, x, y, milk, lemon):
    s.path(f"M{x - 24} {y}h48c0 22-8 32-24 32s-24-10-24-32z", "#fff", INK, 1.8)
    s.path(f"M{x + 24} {y + 5}c14-2 14 16-3 16", stroke=INK, width=1.8)
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="7" fill="{"#e8d3b4" if milk else "#a8652a"}" stroke="{INK}" stroke-width="1.8"/>')
    if lemon:
        s.dot(x + 12, y - 5, "#ffe14d", 10)
        s.ring(x + 12, y - 5, 10, 10, "#b39700", 1.5, dash="")
        for a, b in ((-8, 0), (8, 0), (0, -8), (0, 8)):
            s.line(x + 12, y - 5, x + 12 + a, y - 5 + b, "#b39700", 1)
    if milk:
        s.path(f"M{x - 16} {y}q5-5 9 0t9 0", stroke="#fff", width=3)


def room(t, num):
    s, g = Sheet(700, 316), 272
    s.line(0, g, 700, g, GREY, 2)
    s.rect(30, 178, 178, 10, WOOD, INK, 1.5, r=2)
    s.rect(40, 226, 158, 8, WOOD, INK, 1.5, r=2)
    for x in (46, 192):
        s.line(x, 188, x, 256, INK, 3)
        s.dot(x, 262, INK, 9)
        s.dot(x, 262, "#ddd", 4)
    s.path("M52 178c-8-26 2-42 22-42s30 16 22 42z", "#5b88b5", INK, 1.5)
    s.path("M52 158l-16-14M97 148c16-4 16 20 0 20", stroke=INK, width=3)
    s.dot(74, 133, INK, 3.5)
    s.rect(124, 154, 66, 24, "#f0c58c", INK, 1.5, r=4)
    s.path("M124 160q8 10 16 0t16 0t17 0t17 0v-8h-66z", "#fff", INK, 1.2)
    s.dot(157, 148, "#c0392b", 5)
    s.add(guard(246, g, look=-1, arm=5), person("alice", 312, g, look=1), person("abel", 372, g, s=.95, look=1), person("oliver", 440, g, look=1, arm=5))
    s.line(447, 197, 470, 220, "#fff", 11)
    s.line(447, 197, 470, 220, "#2f6f8f", 8)
    s.dot(471, 221, "#f0cba8", 4.6)
    s.poly([(462, 215), (486, 215), (486, 204), (464, 208)], "#f0c58c", INK, 1.2)
    s.dot(478, 201, "#c0392b", 2.8)
    s.path("M474 180h20c0 9-3 13-10 13s-10-4-10-13z", "#fff", INK, 1.4)
    s.path("M494 182c7-1 7 7-1 7", stroke=INK, width=1.4)
    s.rect(530, 118, 116, 154, "#7d5a3a", INK, 2)
    s.dot(542, 206, "#e3b23c", 4)
    s.rect(536, 130, 104, 62, "#fff", INK, 1.2, r=2)
    for i, words in enumerate(t["card"]):
        s.text(588, 148 + i * 18, words, size=14)
    s.rect(500, 14, 176, 78, WOOD, INK, 2, r=6)
    lamp(s, 530, 44, True)
    lamp(s, 646, 44, True)
    s.text(530, 82, t["tea"], size=15)
    s.text(646, 82, t["cake"], size=15)
    bell(s, 588, 50)
    s.text(588, 296, t["door"], size=15)
    s.add(cat(505, g, .8))
    return s


def gap(s, x, y, on, closed=None):
    """A gap in the wire of 44 px, with its lamp above. A burning lamp closes it, if nothing else is said."""
    closed = on if closed is None else closed
    s.dot(x, y, INK, 4)
    s.dot(x + 44, y, INK, 4)
    if closed:
        s.line(x, y, x + 44, y, BLUE, 4)
    else:
        s.line(x, y, x + 36, y - 20, INK, 3)
    lamp(s, x + 22, y - 32, on, 9)


def wires(t, num):
    s = Sheet(700, 452)
    for i, (word, when) in enumerate(zip([*t["wires"], ""], t["when"], strict=True)):
        y = (84, 212, 330, 416)[i]
        if word:
            s.text(20, y + (49 if i == 2 else 6), word, at="start", bold=True, size=18)
        s.line(104, y, 150, y, BLUE, 4)
        s.text(560, y + 6, when, size=15)
        if i == 0:
            for dy, on in ((-24, True), (36, False)):
                s.path(f"M150 {y}V{y + dy}H220", stroke=BLUE if on else GREY, width=4)
                gap(s, 220, y + dy, on)
                s.path(f"M264 {y + dy}H340V{y}", stroke=BLUE if on else GREY, width=4)
            s.line(340, y, 410, y, BLUE, 4)
            bell(s, 430, y)
        elif i == 1:
            s.line(150, y, 180, y, BLUE, 4)
            gap(s, 180, y, True)
            s.line(224, y, 276, y, BLUE, 4)
            gap(s, 276, y, False)
            s.line(320, y, 410, y, GREY, 4)
            bell(s, 430, y, False)
        else:
            s.line(150, y, 220, y, BLUE, 4)
            gap(s, 220, y, i == 3, closed=i == 2)
            s.line(264, y, 410, y, BLUE if i == 2 else GREY, 4)
            bell(s, 430, y, i == 2)
        if i < 2:
            s.line(20, (148, 260)[i], 680, (148, 260)[i], "#ddd", 1.5)
    return s


def tree(t, num):
    s = Sheet(700, 270)
    for n in (1, 2, 3):
        y, k = 20 + (n - 1) * 84, 2**n
        s.text(16, y + 24, t["lamps"][n - 1], at="start", bold=True, size=15)
        s.text(684, y + 24, f"{k}", at="end", bold=True, size=20)
        for i in range(k):
            x = 90 + (i + .5) * 540 / k
            word = "".join(t["f"] if i >> (n - 1 - j) & 1 else t["t"] for j in range(n))
            w = 26 + 14 * n
            s.rect(x - w / 2, y, w, 36, BLUE if word[-1] == t["t"] else "#fff", INK, 1.5, r=5, opacity=.25 if word[-1] == t["t"] else None)
            s.text(x, y + 24, " ".join(word), bold=True, size=17)
            if n < 3:
                for d in (-1, 1):
                    s.line(x, y + 38, x + d * 540 / k / 4, y + 82, GREY, 2)
    s.text(684, 250, t["cases"], at="end", size=15)
    return s


def cups(t, num):
    s = Sheet(700, 330)
    s.rect(12, 34, 184, 34, "#fff", INK, 1.5, r=3)
    s.text(104, 56, t["label"], italic=True, size=15)
    names = [f'{t["milk"]} + {t["lemon"]}', t["milk"], t["lemon"], t["plain"]]
    for i, ((milk, lemon), name) in enumerate(zip(CUPS, names, strict=True)):
        x = 262 + i * 118
        cup(s, x, 58, milk, lemon)
        s.text(x, 112, name, size=15)
    for j, (values, words) in enumerate(zip(READINGS.values(), t["read"], strict=True)):
        y = 134 + j * 64
        s.rect(16, y, 668, 54, SAND, r=8)
        s.text(30, y + 33, words, at="start", bold=True, size=15)
        for i, ok in enumerate(values):
            x = 262 + i * 118
            if ok:
                s.path(f"M{x - 13} {y + 27}l9 10l18-22", stroke=BLUE, width=5)
            else:
                s.path(f"M{x - 9} {y + 18}l18 18m0-18l-18 18", stroke=ORANGE, width=3)
    return s


def scales(t, num):
    s = Sheet(700, 350)
    s.poly([(350, 60), (330, 196), (370, 196)], WOOD, INK, 1.5)
    s.line(180, 62, 520, 62, INK, 6)
    s.dot(350, 62, "#e3b23c", 8)
    for x, colour, name in ((200, "#a8492e", t["o"]), (500, "#5b88b5", t["a"])):
        s.line(x, 62, x - 56, 158, GREY, 2)
        s.line(x, 62, x + 56, 158, GREY, 2)
        s.rect(x - 64, 156, 128, 8, "#999", INK, 1.5, r=3)
        s.rect(x - 38, 112, 76, 44, colour, INK, 1.5, r=5)
        s.path(f"M{x - 12} 112v-9h24v9", stroke=INK, width=3)
        s.text(x, 139, name, "#fff", bold=True, size=15)
        s.text(x, 186, "a" if x < 350 else "b", italic=True, size=18)
    s.line(290, 197, 410, 197, INK, 3)
    y = 268
    s.line(30, y, 350, y, BLUE, 7)
    s.arrow(362, y, 672, y, ORANGE, 3, dash="7 5")
    s.dot(350, y, BLUE, 9)
    s.text(350, y + 30, "b", italic=True, size=18)
    s.text(190, y + 30, t["less"], size=15)
    s.text(516, y + 30, t["greater"], size=15)
    s.text(350, y - 18, t["equal"], size=15)
    s.path(f"M34 {y + 44}v8h324v-8", stroke=BLUE, width=2.5)
    s.text(196, y + 72, t["ng"], bold=True)
    return s


def lines(s, x, y, words, **how):
    for i, part in enumerate(words.split("|")):
        s.text(x, y + i * 20, part, **({"size": 15} | how | ({"bold": True} if i == 0 else {})))


def road(t, num):
    s = Sheet(700, 416)
    s.rect(240, 12, 220, 40, SAND, INK, 1.5, r=9)
    s.text(350, 38, t["parts"], bold=True)
    at = (120, 350, 580)
    for x, words, need in zip(at, t["boxes"], t["need"], strict=True):
        s.arrow(350, 54, x, 90, INK, 2)
        s.rect(x - 95, 94, 190, 62, BLUE, INK, 1.5, r=9, opacity=.18)
        s.text(x, 119, words, bold=True)
        s.text(x, 142, need, size=15)
        s.arrow(x, 158, x, 188, INK, 2)
    s.rect(24, 192, 652, 40, SAND, INK, 1.5, r=9)
    s.text(350, 218, t["table"], bold=True)
    for (x, w, y), words in zip(((160, 290, 268), (540, 290, 268), (350, 400, 346)), t["made"], strict=True):
        s.arrow(x, 234, x, y - 4, INK, 2)
        s.rect(x - w / 2, y, w, 58, "#fff", ORANGE, 2, r=9)
        lines(s, x, y + 24, words)
    return s


def draw(lang, t, num):
    pictures = (room, wires, tree, cups, scales, road)
    for n, (picture, title) in enumerate(zip(pictures, t["titles"], strict=True), 1):
        picture(t, num).save(f"{n:02d}", lang, title)


if __name__ == "__main__":
    both(draw, TEXT)
