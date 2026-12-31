"""The pictures of tale 1.4. Run: uv run tools/tales.py figs F1/01-04"""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both

TEXT = {
    "en": dict(
        titles=["Movable rails, a red lamp on a post, a standing sign and an empty board", "The ring of the stuck points inside the ring of the burning lamp",
                "Four sentences in a square, joined in two pairs", "Five sentences one under the other, joined by arrows with the name of each step",
                "The four cases of the lamp and the bell", "The map of tale 1.4"],
        sign=["If the points", "are stuck, the", "red lamp burns."], points="points", stuck="points stuck", burns="lamp burns", dark="lamp dark",
        kin=["the sign", "converse", "inverse", "contrapositive"], four=["If stuck, the lamp burns.", "If the lamp burns, stuck.", "If not stuck, the lamp is dark.", "If the lamp is dark, not stuck."],
        turn="turn round", nots="two nots", steps=["If the points are stuck, the lamp burns.", "The points are not stuck, or the lamp burns.", "The lamp burns, or the points are not stuck.", "The lamp is not dark, or the points are not stuck.", "If the lamp is dark, the points are not stuck."],
        names=["no arrow", "change places", "two nots", "the arrow is back"], lamp=["lamp in order", "lamp broken"], bell=["bell in order", "bell broken"], both="both in order", one="one broken", none="both broken",
        report="the report allows these three", table="truth table: look at all the rows", small=["De Morgan:|\"not\" goes into|a bracket", "the opposite|of an \"if\":|p and not q", "the arrow|as an \"or\":|not p, or q", "change places,|and two nots|cancel"], made="the contrapositive"),
    "vi": dict(
        titles=["Đoạn ray xoay được, đèn đỏ trên cột, một tấm biển đứng và một tấm gỗ trống", "Vòng ghi kẹt nằm trong vòng đèn sáng",
                "Bốn câu xếp thành hình vuông, nối với nhau thành hai cặp", "Năm câu xếp từ trên xuống, nối bằng mũi tên có tên của từng bước",
                "Bốn trường hợp của đèn và chuông", "Bản đồ của chuyện 1.4"],
        sign=["Nếu ghi kẹt", "thì đèn đỏ", "sáng."], points="ghi", stuck="ghi kẹt", burns="đèn sáng", dark="đèn tắt",
        kin=["tấm biển", "mệnh đề đảo", "mệnh đề phản", "mệnh đề phản đảo"], four=["Nếu ghi kẹt thì đèn sáng.", "Nếu đèn sáng thì ghi kẹt.", "Nếu ghi không kẹt thì đèn tắt.", "Nếu đèn tắt thì ghi không kẹt."],
        turn="xoay ngược", nots="hai chữ không", steps=["Nếu ghi kẹt thì đèn sáng.", "Ghi không kẹt, hoặc đèn sáng.", "Đèn sáng, hoặc ghi không kẹt.", "Đèn không tắt, hoặc ghi không kẹt.", "Nếu đèn tắt thì ghi không kẹt."],
        names=["bỏ mũi tên", "đổi chỗ", "thêm hai chữ không", "mũi tên trở lại"], lamp=["đèn tốt", "đèn hỏng"], bell=["chuông tốt", "chuông hỏng"], both="cả hai tốt", one="một thứ hỏng", none="cả hai hỏng",
        report="biên bản cho phép ba trường hợp này", table="bảng chân trị: xem đủ mọi hàng", small=["De Morgan:|\"không\" đi vào|trong ngoặc", "phủ định của|câu \"nếu\":|p và không q", "mũi tên|thành \"hoặc\":|không p, hoặc q", "đổi chỗ, và|hai chữ không|triệt tiêu"], made="mệnh đề phản đảo"),
}
GREEN, WOOD, DARK, RED = "#2f6b4a", "#c9a36b", "#8a6236", "#e0402f"


def guard(x, y, s=1.0, look=1, arm=None):
    """Vernaxa: short, with a long green coat, a cap and a whistle on a string."""
    top = y - 112 * s
    return person(("officer", dict(h=112, coat=GREEN, hair="#5a3a22")), x, y, s, look, arm) + (
        f'<path d="M{x - 5 * look} {top + 34 * s} L{x + 3 * look} {top + 58 * s} L{x + 9 * look} {top + 35 * s}" fill="none" stroke="#fff" stroke-width="1.5"/>'
        f'<circle cx="{x + 3 * look}" cy="{top + 60 * s}" r="4" fill="#e3b23c"/>')


def lamp(s, x, y, on, r=14):
    s.dot(x, y, RED if on else "#6d6d6d", r)
    s.ring(x, y, r, r, INK, 1.8, dash="")
    if on:
        for dx, dy in ((-1, -1), (0, -1.35), (1, -1), (-1.35, 0), (1.35, 0)):
            s.line(x + dx * (r + 3), y + dy * (r + 3), x + dx * (r + 10), y + dy * (r + 10), RED, 2.2)


def crack(s, x, y):
    s.path(f"M{x - 13} {y - 13}l26 26m0-26l-26 26", stroke=ORANGE, width=4)


def bell(s, x, y):
    s.path(f"M{x - 20} {y + 11}c4-5 5-11 5-19a15 15 0 0 1 30 0c0 8 1 14 5 19z", "#e3b23c", INK, 1.8)
    s.dot(x, y + 15, INK, 4)


def lines(s, x, y, words, step=20, **how):
    parts = words.split("|")
    for i, part in enumerate(parts):
        s.text(x, y + i * step - (len(parts) - 1) * step / 2, part, **{"size": 15, **how})


def points(t, num):
    s, g = Sheet(700, 322), 262
    s.rect(0, 196, 700, 126, "#d8e6c3")
    for x in range(20, 700, 34):
        s.line(x, 272, x + 10, 306, DARK, 5)
    for x in range(262, 420, 30):
        s.line(x, 266 - (x - 262) * .36, x + 26, 278 - (x - 262) * .36, DARK, 5)
    s.line(0, 278, 700, 278, "#59606a", 4)
    s.line(0, 298, 700, 298, "#59606a", 4)
    s.path("M200 278C270 276 330 240 430 206", stroke="#59606a", width=4)
    s.path("M200 298C290 294 350 256 452 216", stroke="#59606a", width=4)
    s.path("M200 298C240 297 268 290 296 280", stroke=ORANGE, width=6)
    s.path("M262 274q8-15 18-2q5 3 12 3h-34q-7 0 4-1z", "#b98a5a", INK, 1.2)
    s.line(290, 275, 294, 266, INK, 1.3)
    s.text(240, 252, t["points"], size=15)
    s.rect(505, 96, 8, 160, DARK, INK, 1.2)
    lamp(s, 509, 84, True, 16)
    s.rect(617, 130, 8, 126, DARK, INK, 1.2)
    s.rect(550, 56, 142, 82, "#fff", INK, 2, r=4)
    for i, words in enumerate(t["sign"]):
        s.text(621, 80 + i * 22, words, size=16)
    s.add(guard(82, g, look=1, arm=5), person("alice", 168, g - 6, look=1), person("oliver", 330, 208, look=-1, arm=-5))
    s.rect(196, 112, 104, 62, WOOD, INK, 2, r=3)
    return s


def rings(t, num):
    s = Sheet(700, 270)
    s.rect(14, 14, 672, 242, SAND, GREY, 1.5, r=10)
    s.add(f'<ellipse cx="280" cy="136" rx="230" ry="102" fill="{RED}" fill-opacity=".14" stroke="{RED}" stroke-width="2.5"/>')
    s.add(f'<ellipse cx="220" cy="152" rx="130" ry="58" fill="{BLUE}" fill-opacity=".2" stroke="{BLUE}" stroke-width="2.5"/>')
    lamp(s, 212, 66, True, 10)
    s.text(244, 71, t["burns"], at="start", bold=True)
    s.text(220, 158, t["stuck"], bold=True)
    lamp(s, 548, 60, False, 10)
    s.text(568, 65, t["dark"], at="start", bold=True)
    s.dot(600, 150, INK, 7)
    return s


def square(t, num):
    s = Sheet(700, 330)
    spots = ((12, 14), (428, 14), (12, 214), (428, 214))
    for (x, y), name, words, k in zip(spots, t["kin"], t["four"], (0, 1, 1, 0), strict=True):
        s.rect(x, y, 260, 88, (BLUE, ORANGE)[k], INK, 1.6, r=10, opacity=.18)
        s.text(x + 130, y + 34, name, bold=True, size=17)
        s.text(x + 130, y + 62, words, size=15)
    for d in (-4, 4):
        s.line(272 + d, 102 - d, 428 + d, 214 - d, BLUE, 3)
        s.line(428 + d, 102 + d, 272 + d, 214 + d, ORANGE, 3)
    s.arrow(276, 58, 424, 58, GREY, 2)
    s.text(350, 46, t["turn"], size=15, italic=True)
    s.arrow(276, 258, 424, 258, GREY, 2)
    s.text(350, 284, t["turn"], size=15, italic=True)
    s.arrow(142, 106, 142, 210, GREY, 2)
    s.text(156, 164, t["nots"], size=15, italic=True, at="start")
    s.arrow(558, 106, 558, 210, GREY, 2)
    s.text(544, 164, t["nots"], size=15, italic=True, at="end")
    return s


def chain(t, num):
    s = Sheet(700, 392)
    signs = ("p ⇒ q", "¬p ∨ q", "q ∨ ¬p", "¬(¬q) ∨ ¬p", "¬q ⇒ ¬p")
    for i, (words, tex) in enumerate(zip(t["steps"], signs, strict=True)):
        y, end = 12 + i * 82, i in (0, 4)
        s.rect(20, y, 660, 40, BLUE if end else "#fff", INK, 1.6, r=10, opacity=.18 if end else 1)
        s.text(110, y + 26, tex, size=17)
        s.text(430, y + 26, words, size=17)
        if i < 4:
            s.arrow(110, y + 43, 110, y + 79, INK, 2.5)
            s.text(130, y + 66, t["names"][i], size=15, italic=True, at="start")
    return s


def report(t, num):
    s = Sheet(700, 372)
    s.rect(136, 34, 548, 296, ORANGE, None, r=12, opacity=.0)
    for i, a in enumerate((True, False)):
        s.text(280 + i * 264, 24, t["lamp"][i], bold=True)
        s.text(12, 112 + i * 148, t["bell"][i], at="start", bold=True, size=15)
        for j, b in enumerate((True, False)):
            x, y, good = 156 + i * 264, 38 + j * 148, a + b
            s.rect(x, y, 248, 136, "#eee" if good == 2 else "#fff", GREY if good == 2 else INK, 1.6, r=8)
            s.dot(x + 74, y + 40, "#f3b6ae" if a else "#c9c9c9", 16)
            s.ring(x + 74, y + 40, 16, 16, INK, 1.8, dash="")
            s.rect(x + 67, y + 55, 14, 9, "#6d6d6d", INK, 1.2)
            bell(s, x + 172, y + 48)
            for cx, fine in ((x + 74, a), (x + 172, b)):
                if fine:
                    s.path(f"M{cx + 24} {y + 60}l7 8 14-18", stroke=BLUE, width=4)
                else:
                    crack(s, cx, y + 46)
            s.text(x + 124, y + 116, (t["none"], t["one"], t["both"])[good], size=16, bold=good == 0)
    s.path("M412 32H674V328H150V180H412Z", stroke=ORANGE, width=4)
    s.text(412, 356, t["report"], size=16, colour="#a3541a", bold=True)
    return s


def road(t, num):
    s = Sheet(700, 262)
    s.rect(110, 12, 480, 50, SAND, INK, 2, r=10)
    s.text(350, 43, t["table"], bold=True, size=17)
    for x, words in zip((8, 182, 356, 530), t["small"], strict=True):
        s.rect(x, 100, 162, 86, BLUE, INK, 1.5, r=10, opacity=.18)
        s.arrow(max(130, min(570, x + 81)), 64, x + 81, 97, INK, 2)
        for i, words in enumerate(words.split("|")):
            s.text(x + 81, 126 + i * 22, words, size=15, bold=True)
    s.arrow(437, 188, 480, 212, INK, 2)
    s.arrow(611, 188, 570, 212, INK, 2)
    s.rect(400, 214, 250, 40, "#fff", INK, 2, r=10)
    s.text(525, 240, t["made"], bold=True, size=16)
    return s


def draw(lang, t, num):
    pictures = (points, rings, square, chain, report, road)
    for n, (picture, title) in enumerate(zip(pictures, t["titles"], strict=True), 1):
        picture(t, num).save(f"{n:02d}", lang, title)


if __name__ == "__main__":
    both(draw, TEXT)
