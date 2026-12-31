"""The pictures of tale 1.5. Run: uv run tools/tales.py figs F1/01-05"""
from kit import person
from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import LEFT

TEXT = {
    "en": dict(
        titles=["Two boards on two nights, with the lamps p and not p and a bell", "Three platforms with signs, smoke, a flag, and the travellers",
                "One arrow and four ways to begin", "The third chain as boxes that lie on each other", "Two questions about an argument", "The map of tale 1.5"],
        night=["train from platform 1", "no train from platform 1"], boards=['"or"', '"and"'], p="p", n="not p", rings="rings", silent="silent",
        wind="wind from the south", signs=["If the train leaves|from platform 1,|smoke rises over|the station.", None, "If the wind blows|from the north, the|train does not leave|from platform 3."],
        p6="divisible by 6", even="even", ways=[("p", "so q", "modus ponens"), ("not q", "so not p", "modus tollens"), ("q", "so p?", "broken by 4"), ("not p", "so not q?", "broken by 4")], known="known",
        given=["If the points are stuck,|the red lamp burns.", "The lamp is dark.", "Platform 2,|or the points are stuck."], steps=["The points are not stuck.", "The train leaves from platform 2."], tollens="modus tollens", other="one part falls away",
        ask=["Does the end follow?", "Are the premises true?"], how=["look at the rows", "go and look"], yes="yes", no="no", trust="The end is true.", noend="This argument tells us|nothing about the end.", seven="7 is even, so 49 is even",
        search="look for a bad row:|all premises true, end false", none="there is none", some="there is one", valid="valid argument", bad="not valid", forms="modus ponens|modus tollens|chain rule", falls="from q to p|from not p to not q", prem="premises are true", end="the end is true"),
    "vi": dict(
        titles=["Hai tấm bảng trong hai đêm, có đèn p, đèn không p và chuông", "Ba sân ga với ba tấm biển, khói, lá cờ và các hành khách",
                "Một mũi tên và bốn cách bắt đầu", "Lập luận thứ ba vẽ thành các ô dựa lên nhau", "Hai câu hỏi cho một lập luận", "Bản đồ của chuyện 1.5"],
        night=["tàu chạy từ sân ga số 1", "tàu không chạy từ đó"], boards=['"hoặc"', '"và"'], p="p", n="không p", rings="reo", silent="im",
        wind="gió từ phía nam", signs=["Nếu tàu chạy|từ sân ga số 1|thì có khói bay|trên nhà ga.", None, "Nếu gió thổi từ|phía bắc thì tàu|không chạy từ|sân ga số 3."],
        p6="chia hết cho 6", even="chẵn", ways=[("p", "vậy q", "modus ponens"), ("không q", "vậy không p", "modus tollens"), ("q", "vậy p?", "sai với số 4"), ("không p", "vậy không q?", "sai với số 4")], known="đã biết",
        given=["Nếu ghi kẹt|thì đèn đỏ sáng.", "Đèn đang tắt.", "Sân ga số 2,|hoặc ghi kẹt."], steps=["Ghi không kẹt.", "Tàu chạy từ sân ga số 2."], tollens="modus tollens", other="một phần bị loại",
        ask=["Kết luận có suy ra được không?", "Các tiền đề có đúng không?"], how=["xem các hàng của bảng", "phải đi xem"], yes="có", no="không", trust="Kết luận đúng.", noend="Lập luận này chưa cho biết|kết luận đúng hay sai.", seven="7 chẵn, vậy 49 chẵn",
        search="tìm hàng xấu: mọi tiền đề|đều đúng, kết luận sai", none="không có", some="có một hàng", valid="lập luận hợp lệ", bad="không hợp lệ", forms="modus ponens|modus tollens|quy tắc bắc cầu", falls="từ q sang p|từ không p sang không q", prem="các tiền đề đúng", end="kết luận đúng"),
}
GREEN, WOOD, DARK, GOLD = "#2f6b4a", "#c9a36b", "#8a6236", "#ffd34d"


def guard(x, y, s=1.0, look=1, arm=None):
    """Vernaxa: short, with a long green coat, a cap and a whistle on a string."""
    top = y - 112 * s
    return person(("officer", dict(h=112, coat=GREEN, hair="#5a3a22")), x, y, s, look, arm) + (
        f'<path d="M{x - 5 * look} {top + 34 * s} L{x + 3 * look} {top + 58 * s} L{x + 9 * look} {top + 35 * s}" fill="none" stroke="#fff" stroke-width="1.5"/>'
        f'<circle cx="{x + 3 * look}" cy="{top + 60 * s}" r="4" fill="#e3b23c"/>')


def lines(s, x, y, words, step=20, **how):
    parts = words.split("|")
    for i, part in enumerate(parts):
        s.text(x, y + i * step - (len(parts) - 1) * step / 2, part, **{"size": 15, **how})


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


def boards(t, num):
    s = Sheet(700, 272)
    for j, words in enumerate(t["night"]):
        s.text(240 + j * 304, 24, words, bold=True, size=15)
    for i, name in enumerate(t["boards"]):
        y = 40 + i * 114
        s.text(14, y + 56, name, at="start", bold=True, size=18)
        for j, p in enumerate((True, False)):
            x, on = 96 + j * 304, i == 0
            s.rect(x, y, 288, 100, "#efdcbd", DARK, 2, r=8)
            lamp(s, x + 54, y + 42, p)
            lamp(s, x + 134, y + 42, not p)
            s.text(x + 54, y + 82, t["p"], size=16)
            s.text(x + 134, y + 82, t["n"], size=16)
            bell(s, x + 232, y + 44, on)
            s.text(x + 232, y + 82, t["rings"] if on else t["silent"], size=15, bold=on)
    return s


def station(t, num):
    s = Sheet(700, 420)
    s.add('<g transform="translate(0 20)">')
    s.rect(250, 66, 200, 62, "#efdcbd", DARK, 2)
    s.poly([(238, 68), (350, 26), (462, 68)], "#a8563a", INK, 1.5)
    s.rect(290, 18, 20, 32, "#8d5b45", INK, 1.5)
    for x, y, r in ((300, 8, 9), (286, 2, 11), (268, 4, 13), (246, 12, 14)):
        s.dot(x, y + 6, "#9a9a9a", r)
    s.line(400, 45, 400, 4, INK, 2.5)
    s.poly([(400, 6), (400, 26), (360, 20), (364, 12)], ORANGE, INK, 1.2)
    s.arrow(620, 40, 500, 40, BLUE, 3)
    s.text(560, 26, t["wind"], size=16, italic=True)
    s.rect(280, 84, 34, 28, "#cfe3f2", INK, 1.5)
    s.rect(386, 84, 34, 28, "#cfe3f2", INK, 1.5)
    s.rect(334, 80, 32, 48, "#7d5a3a", INK, 1.5)
    for i, words in enumerate(t["signs"]):
        x = 14 + i * 230
        s.rect(x, 356, 212, 26, "#ddd6c8", INK, 1.5)
        s.dot(x + 192, 369, "#fff", 11)
        s.ring(x + 192, 369, 11, 11, INK, 1.2, dash="")
        s.text(x + 192, 375, i + 1, bold=True)
        s.rect(x + 101, 240, 8, 116, DARK, INK, 1)
        s.rect(x + 14, 142, 184, 100, "#fff", INK, 2, r=4)
        parts = words.split("|") if words else []
        for j, part in enumerate(parts):
            s.text(x + 106, 197 + (j - (len(parts) - 1) / 2) * 21, part, size=15)
        if not words:
            for k in range(3):
                s.line(x + 30, 170 + k * 22, x + 180, 170 + k * 22, "#8a8a8a", 2, dash="9 5")
            for k in range(38):
                fx, fy = x + 24 + k * 47 % 166, 152 + k * 31 % 82
                s.add(f'<circle cx="{fx}" cy="{fy}" r="{9 + k % 4 * 2}" fill="#eaf4fb" stroke="#a9cbe0" stroke-width="1.2"/>')
        if i < 2:
            for dx in (216, 226):
                s.line(x + dx, 392, x + dx, 360, "#59606a", 3)
    s.add(person("oliver", 66, 356, s=.92, look=1, arm=50), guard(302, 356, s=.92, look=1, arm=60), person("alice", 640, 356, s=.92, look=-1, arm=50))
    for x in (92, 588):
        s.rect(x, 334, 26, 21, "#8d5b45", INK, 1.5, r=3)
        s.path(f"M{x + 8} 334v-6h10v6", stroke=INK, width=1.8)
    s.add("</g>")
    return s


def ways(t, num):
    s = Sheet(700, 316)
    for i, (start, end, why) in enumerate(t["ways"]):
        x, y, good, left = 10 + i % 2 * 346, 10 + i // 2 * 152, i < 2, i in (0, 3)
        colour = BLUE if good else ORANGE
        s.rect(x, y, 334, 140, colour, colour, 1.5, r=10, opacity=.1)
        for cx, words in ((x + 78, t["p6"]), (x + 256, t["even"])):
            s.rect(cx - 64, y + 14, 128, 34, "#fff", INK, 1.5, r=8)
            s.text(cx, y + 37, words, size=15)
        s.arrow(x + 144, y + 31, x + 190, y + 31, INK, 2.5)
        a, b = (x + 78, x + 256) if left else (x + 256, x + 78)
        s.text(a, y + 78, start, bold=True, size=17)
        s.text(b, y + 78, end, bold=True, size=17, colour=colour if good else "#a3541a")
        k = 1 if left else -1
        if good:
            s.arrow(a + 46 * k, y + 72, b - 56 * k, y + 72, BLUE, 3)
        else:
            s.line(a + 46 * k, y + 72, (a + b) / 2 - 8 * k, y + 72, ORANGE, 3, dash="7 5")
            s.path(f"M{(a + b) / 2 - 7} {y + 65}l14 14m0-14l-14 14", stroke=ORANGE, width=3.5)
        s.text(x + 167, y + 120, why, italic=True, size=16)
    return s


def third(t, num):
    assert LEFT == [(True, False, False)]
    s = Sheet(700, 306)
    for (x, w), words in zip(((10, 220), (246, 160), (440, 250)), t["given"], strict=True):
        s.rect(x, 12, w, 64, SAND, INK, 1.8, r=10)
        lines(s, x + w / 2, 49, words, size=16)
    s.rect(76, 130, 280, 52, "#fff", INK, 1.8, r=10)
    s.text(216, 162, t["steps"][0], bold=True)
    s.arrow(140, 78, 170, 126, INK, 2)
    s.arrow(320, 78, 270, 126, INK, 2)
    s.text(366, 162, t["tollens"], at="start", italic=True, size=15)
    s.rect(236, 238, 330, 52, BLUE, INK, 2, r=10, opacity=.2)
    s.text(401, 270, t["steps"][1], bold=True)
    s.arrow(240, 184, 320, 234, INK, 2)
    s.arrow(560, 78, 500, 234, INK, 2)
    s.text(548, 206, t["other"], at="start", italic=True, size=15)
    return s


def ask(t, num):
    s = Sheet(700, 336)
    for i in (0, 1):
        y = 12 + i * 126
        s.rect(20, y, 270, 74, SAND, INK, 1.8, r=10)
        s.text(155, y + 32, t["ask"][i], bold=True)
        s.text(155, y + 57, t["how"][i], italic=True, size=15)
        s.arrow(294, y + 37, 420, y + 37, ORANGE, 2.5)
        s.text(355, y + 28, t["no"], bold=True, size=15)
        s.arrow(155, y + 77, 155, y + 122, BLUE, 3)
        s.text(167, y + 106, t["yes"], at="start", bold=True, size=15)
    s.rect(424, 12, 256, 200, ORANGE, ORANGE, 1.5, r=10, opacity=.13)
    lines(s, 552, 58, t["noend"], bold=True, size=16)
    s.text(552, 180, t["seven"], italic=True, size=16)
    s.rect(20, 264, 270, 56, BLUE, INK, 2, r=10, opacity=.2)
    s.text(155, 298, t["trust"], bold=True, size=17)
    return s


def road(t, num):
    s = Sheet(700, 386)
    s.rect(200, 10, 300, 60, SAND, INK, 2, r=10)
    lines(s, 350, 45, t["search"], bold=True)
    for x, xs, words, name, more, colour in ((150, 290, t["none"], t["valid"], t["forms"], BLUE), (550, 410, t["some"], t["bad"], t["falls"], ORANGE)):
        s.arrow(xs, 72, x, 116, INK, 2)
        s.text(x + (-26 if x < 300 else 26), 98, words, italic=True, size=15, at="end" if x < 300 else "start")
        s.rect(x - 130, 120, 260, 118, colour, INK, 1.6, r=10, opacity=.18)
        s.text(x, 146, name, bold=True, size=17)
        lines(s, x, 194, more)
    s.rect(390, 260, 240, 44, "#fff", INK, 1.8, r=10)
    s.text(510, 288, t["prem"], bold=True, size=16)
    s.rect(230, 328, 240, 46, BLUE, INK, 2, r=10, opacity=.2)
    s.text(350, 357, t["end"], bold=True, size=17)
    s.arrow(180, 240, 280, 324, INK, 2)
    s.arrow(470, 306, 430, 325, INK, 2)
    return s


def draw(lang, t, num):
    pictures = (boards, station, ways, third, ask, road)
    for n, (picture, title) in enumerate(zip(pictures, t["titles"], strict=True), 1):
        picture(t, num).save(f"{n:02d}", lang, title)


if __name__ == "__main__":
    both(draw, TEXT)
