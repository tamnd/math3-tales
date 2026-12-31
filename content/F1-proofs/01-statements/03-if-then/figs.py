"""The pictures of tale 1.3. Run: uv run tools/tales.py figs F1/01-03"""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ROWS, arrow

TEXT = {
    "en": dict(
        titles=["A crossroads with a signpost, the sun, and a flooded road on the left", "Four kinds of day: rain or sun, flood or dry road",
                "The integers from -5 to 5 with a mark for n > 2 and a mark for n squared > 4", "The ring of the days with rain inside the ring of the days with a flood",
                "The numbers from 0 to 12: divisible by 4, even, or odd", "The map of tale 1.3"],
        sign=["If it rains, the left", "road is flooded."], lies="THIS SIGN LIES", left="left road", keeps="keeps its word", breaks="breaks its word", today="today",
        head=["rain", "no rain"], side=["flood", "dry road"], up="n > 2", down="n² > 4", rain="days with rain", flood="days with a flood", dry="days with a dry road",
        four="divisible by 4", even="even", odd="odd", ifthen="if p, then q", false="false only when|p is true and q is false", conv="if q, then p", convs="the converse, a new|sentence with its own reason",
        iff="p if and only if q", iffs="both arrows, so two reasons", sets="as a picture: the ring p|lies inside the ring q", only="p only if q|the same arrow"),
    "vi": dict(
        titles=["Ngã ba với tấm biển chỉ đường, mặt trời, và con đường bên trái ngập nước", "Bốn loại ngày: mưa hay nắng, đường ngập hay khô",
                "Các số nguyên từ -5 đến 5, có dấu cho n > 2 và dấu cho n bình phương > 4", "Vòng những ngày mưa nằm trong vòng những ngày đường ngập",
                "Các số từ 0 đến 12: chia hết cho 4, chẵn, hoặc lẻ", "Bản đồ của chuyện 1.3"],
        sign=["Nếu trời mưa thì đường", "bên trái ngập nước."], lies="BIỂN NÀY NÓI DỐI", left="đường bên trái", keeps="giữ lời", breaks="thất hứa", today="hôm nay",
        head=["có mưa", "không mưa"], side=["đường ngập", "đường khô"], up="n > 2", down="n² > 4", rain="ngày mưa", flood="ngày đường ngập", dry="ngày đường khô",
        four="chia hết cho 4", even="số chẵn", odd="số lẻ", ifthen="nếu p thì q", false="chỉ sai khi|p đúng mà q sai", conv="nếu q thì p", convs="mệnh đề đảo, một câu|mới, cần lý do riêng",
        iff="p khi và chỉ khi q", iffs="cả hai mũi tên, vậy hai lý do", sets="vẽ thành hình: vòng p|nằm trong vòng q", only="p chỉ khi q|cũng là mũi tên ấy"),
}
WATER, GREEN = "#9cc7ea", "#2f6b4a"


def guard(x, y, s=1.0, look=1, arm=None):
    """Vernaxa: short, with a long green coat, a cap and a whistle on a string."""
    top = y - 112 * s
    return person(("officer", dict(h=112, coat=GREEN, hair="#5a3a22")), x, y, s, look, arm) + (
        f'<path d="M{x - 5 * look} {top + 34 * s} L{x + 3 * look} {top + 58 * s} L{x + 9 * look} {top + 35 * s}" fill="none" stroke="#fff" stroke-width="1.5"/>'
        f'<circle cx="{x + 3 * look}" cy="{top + 60 * s}" r="4" fill="#e3b23c"/>')


def sun(s, x, y, r=16):
    s.dot(x, y, "#ffc93c", r)
    for dx, dy in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7)):
        s.line(x + dx * (r + 5), y + dy * (r + 5), x + dx * (r + 13), y + dy * (r + 13), "#e0a100", 2.5)


def cloud(s, x, y):
    for dx, dy, r in ((-16, 4, 13), (0, -5, 17), (17, 3, 14)):
        s.dot(x + dx, y + dy, "#8d99a6", r)
    for dx in (-16, -4, 8, 20):
        s.line(x + dx, y + 22, x + dx - 6, y + 36, BLUE, 2.5)


def waves(s, x, y, w, rows=2):
    for i in range(rows):
        s.path(f"M{x} {y + i * 11}" + "q6 -6 12 0t12 0" * int(w // 24), stroke=BLUE, width=2)


def cross(t, num):
    s = Sheet(700, 320)
    s.rect(0, 150, 700, 170, "#d8e6c3")
    s.poly([(0, 176), (0, 232), (300, 262), (330, 216)], WATER, BLUE, 1.5)
    s.poly([(700, 176), (700, 232), (400, 262), (370, 216)], "#e5cfa4", "#b99a63", 1.5)
    s.poly([(300, 262), (330, 216), (370, 216), (400, 262), (440, 320), (260, 320)], "#e5cfa4", "#e5cfa4", 0)
    waves(s, 30, 200, 210)
    s.path("M118 196c0-14 34-14 40-4c-2 14-34 16-40 4z", "#fff", INK, 1.5)
    s.dot(116, 184, "#fff", 9)
    s.ring(116, 184, 9, 9, INK, 1.5, dash="")
    s.poly([(108, 184), (97, 188), (109, 190)], ORANGE, INK, 1)
    s.dot(114, 182, INK, 1.8)
    sun(s, 620, 52, 22)
    s.rect(344, 60, 12, 178, "#8a6236", INK, 1.5)
    s.poly([(214, 62), (244, 34), (470, 34), (470, 90), (244, 90)], "#fff", INK, 2)
    s.text(354, 58, t["sign"][0], size=15)
    s.text(354, 79, t["sign"][1], size=15)
    s.rect(264, 104, 172, 30, "#8a6236", INK, 1.5, r=3)
    s.text(350, 125, t["lies"], "#fff", bold=True, size=15)
    s.add(person("oliver", 456, 268, look=-1, arm=65), guard(536, 270, look=-1, arm=-10))
    for x in (420, 402):
        s.path(f"M{x - 8} 280h10l7 5v5h-17z", "#3d3a5c", INK, 1)
    s.text(110, 282, t["left"], size=15)
    return s


def days(t, num):
    s = Sheet(700, 372)
    s.text(270, 24, t["head"][0], bold=True)
    s.text(534, 24, t["head"][1], bold=True)
    for i, (rain, flood) in enumerate(((True, True), (False, True), (True, False), (False, False))):
        x, y, ok = 146 + i % 2 * 264, 38 + i // 2 * 164, arrow(rain, flood)
        s.rect(x, y, 248, 150, "#fff" if ok else "#fdebdc", INK if ok else ORANGE, 1.5 if ok else 4, r=8)
        cloud(s, x + 58, y + 40) if rain else sun(s, x + 58, y + 44)
        s.rect(x + 18, y + 98, 212, 34, WATER if flood else "#e5cfa4", "#7a9cb8" if flood else "#b99a63", 1.5, r=4)
        if flood:
            waves(s, x + 28, y + 111, 190)
        s.text(x + 172, y + 42, t["keeps"] if ok else t["breaks"], bold=not ok, size=15)
        if flood and not rain:
            s.text(x + 58, y + 88, t["today"], italic=True, size=15)
        if ok:
            s.path(f"M{x + 160} {y + 80}l7 8l16-17", stroke=BLUE, width=4)
        else:
            s.path(f"M{x + 163} {y + 62}l18 18m0-18l-18 18", stroke=ORANGE, width=4)
    for i in (0, 1):
        s.text(12, 118 + i * 164, t["side"][i], at="start", bold=True, size=15)
    return s


def numbers(t, num):
    s = Sheet(700, 190)
    y = 100
    s.arrow(86, y, 680, y, INK, 2)
    s.line(110, y, 86, y, INK, 2)
    s.text(16, 56, t["up"], at="start", bold=True)
    s.text(16, 158, t["down"], at="start", bold=True)
    for n in range(-5, 6):
        x = 384 + n * 52
        s.line(x, y - 6, x, y + 6, INK, 2)
        s.text(x - (4 if n < 0 else 0), y + 25, num(n), size=16)
        if n > 2:
            s.dot(x, 50, BLUE, 11)
            s.line(x, 64, x, y - 9, BLUE, 2)
        if n * n > 4:
            s.rect(x - 11, 142, 22, 22, ORANGE, INK, 1)
    return s


def rings(t, num):
    s = Sheet(700, 300)
    s.rect(14, 14, 672, 272, SAND, GREY, 1.5, r=10)
    s.add(f'<ellipse cx="300" cy="160" rx="250" ry="112" fill="{BLUE}" fill-opacity=".15" stroke="{BLUE}" stroke-width="2.5"/>')
    s.add(f'<ellipse cx="230" cy="176" rx="136" ry="66" fill="{ORANGE}" fill-opacity=".22" stroke="{ORANGE}" stroke-width="2.5"/>')
    s.text(300, 78, t["flood"], bold=True)
    s.text(230, 160, t["rain"], bold=True)
    for x, y in ((160, 190), (212, 208), (280, 192), (320, 178)):
        s.dot(x, y, INK, 4)
    for x, y in ((420, 130), (440, 212)):
        s.dot(x, y, INK, 4)
    s.dot(456, 166, INK, 7)
    s.text(470, 171, t["today"], at="start", bold=True, size=15)
    s.text(596, 44, t["dry"], size=15)
    for x, y in ((600, 110), (640, 176), (590, 240)):
        s.dot(x, y, INK, 4)
    return s


def even(t, num):
    s = Sheet(700, 290)
    s.rect(14, 14, 672, 262, SAND, GREY, 1.5, r=10)
    s.add(f'<ellipse cx="270" cy="150" rx="236" ry="112" fill="{BLUE}" fill-opacity=".15" stroke="{BLUE}" stroke-width="2.5"/>')
    s.add(f'<ellipse cx="192" cy="164" rx="126" ry="62" fill="{ORANGE}" fill-opacity=".22" stroke="{ORANGE}" stroke-width="2.5"/>')
    s.text(270, 66, t["even"], bold=True)
    s.text(192, 134, t["four"], bold=True, size=15)
    for x, n in ((110, 0), (164, 4), (218, 8), (272, 12)):
        s.text(x, 180, n, size=20)
    for x, y, n in ((374, 118, 2), (440, 140, 10)):
        s.text(x, y, n, size=20)
    s.dot(396, 188, "#fff", 21)
    s.ring(396, 188, 21, 21, INK, 2.5, dash="")
    s.text(396, 195, 6, size=20, bold=True)
    s.text(598, 60, t["odd"], bold=True)
    for x, y, n in ((556, 100, 1), (630, 104, 3), (584, 150, 5), (644, 170, 7), (560, 204, 9), (622, 232, 11)):
        s.text(x, y, n, size=20)
    return s


def lines(s, x, y, words):
    for i, part in enumerate(words.split("|")):
        s.text(x, y + i * 20, part, size=15)


def road(t, num):
    s = Sheet(700, 384)
    for x, head, words, fill in ((30, t["ifthen"], t["false"], BLUE), (390, t["conv"], t["convs"], ORANGE)):
        s.rect(x, 14, 280, 92, fill, INK, 1.5, r=10, opacity=.18)
        s.text(x + 140, 42, head, bold=True, size=18)
        lines(s, x + 140, 68, words)
    s.arrow(110, 108, 110, 146, INK, 2)
    s.arrow(230, 108, 310, 230, INK, 2)
    s.arrow(530, 108, 440, 230, INK, 2)
    s.rect(16, 150, 220, 118, "#fff", GREY, 1.5, r=10)
    lines(s, 126, 172, t["sets"])
    s.add(f'<ellipse cx="126" cy="232" rx="84" ry="28" fill="{BLUE}" fill-opacity=".15" stroke="{BLUE}" stroke-width="2"/>',
          f'<ellipse cx="104" cy="234" rx="44" ry="19" fill="{ORANGE}" fill-opacity=".22" stroke="{ORANGE}" stroke-width="2"/>')
    s.text(104, 240, "p", italic=True, bold=True)
    s.text(182, 238, "q", italic=True, bold=True)
    s.rect(250, 234, 250, 74, SAND, INK, 2, r=10)
    s.text(375, 264, t["iff"], bold=True, size=18)
    s.text(375, 290, t["iffs"], size=15)
    s.rect(16, 296, 200, 60, "#fff", GREY, 1.5, r=10)
    lines(s, 116, 320, t["only"])
    s.path("M30 60H8V326H14", stroke=INK, width=2)
    return s


def draw(lang, t, num):
    assert len(ROWS) == 4
    pictures = (cross, days, numbers, rings, even, road)
    for n, (picture, title) in enumerate(zip(pictures, t["titles"], strict=True), 1):
        picture(t, num).save(f"{n:02d}", lang, title)


if __name__ == "__main__":
    both(draw, TEXT)
