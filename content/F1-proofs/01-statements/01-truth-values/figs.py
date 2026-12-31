"""The pictures of tale 1.1. Run: uv run tools/tales.py figs F1/01-01"""
from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import EVENS, HOLE

TEXT = {
    "en": dict(
        titles=["The toll house with an oak box, a white bar and the guard of the train", "Five things that are put into the box, and where each one goes",
                "Bars for the even numbers from 4 to 26, each made of two primes", "A sentence with a hole, and three numbers that fill it",
                "The paper goes from the drawer True to the drawer False and back", "Three questions to a sentence, and the two drawers at the end"],
        board=["TOLL", "No coins.", "One sentence each."], box="box", guard="Vernaxa", bar="bar",
        put=["a coin", "When does the night train leave?", "Open the bar!", "7 is a prime number.", "2 + 2 = 5."],
        back="comes back", true="True", false="False", why=["claims nothing", "only asks", "only wants", "it is so", "it is not so"],
        next="and the next?", first="smaller prime", second="other prime",
        hole="A sentence with a hole", put_in="put in", value="value", t="T", f="F",
        liar="This sentence is false.", so_false="It says it is false,|and that is so.", so_true="It says it is false,|and that is not so.",
        q=["Does it claim|something?", "Is every hole filled|and every word sharp?", "Does it never lead back|to its own truth?"],
        no="no", yes="yes", out=["a question, an order", "x + 1 = 3, a large number", "This sentence is false."],
        st="statement", tray="We do not know which? Then it waits in the tray."),
    "vi": dict(
        titles=["Trạm thu phí với chiếc hộp gỗ sồi, thanh chắn trắng và cô trưởng tàu", "Năm thứ được bỏ vào hộp và chỗ đến của từng thứ",
                "Các cột cho số chẵn từ 4 đến 26, cột nào cũng ghép từ hai số nguyên tố", "Một câu có lỗ hổng và ba số lấp vào lỗ",
                "Tờ giấy chạy từ ngăn Đúng sang ngăn Sai rồi quay lại", "Ba câu hỏi dành cho một câu, và hai ngăn kéo ở cuối"],
        board=["TRẠM THU PHÍ", "Không nhận tiền.", "Mỗi người một câu."], box="hộp", guard="Vernaxa", bar="thanh chắn",
        put=["một đồng xu", "Chuyến tàu đêm chạy lúc mấy giờ?", "Mở thanh chắn ra!", "7 là số nguyên tố.", "2 + 2 = 5."],
        back="bị trả lại", true="Đúng", false="Sai", why=["chẳng nói điều gì", "chỉ hỏi", "chỉ ra lệnh", "đúng là như thế", "không phải như thế"],
        next="còn số sau?", first="số nguyên tố nhỏ hơn", second="số nguyên tố kia",
        hole="Một câu có lỗ hổng", put_in="lấp bằng", value="giá trị", t="Đ", f="S",
        liar="Câu này sai.", so_false="Câu ấy bảo mình sai,|và quả đúng là thế.", so_true="Câu ấy bảo mình sai,|mà không phải thế.",
        q=["Có khẳng định|điều gì không?", "Lỗ nào cũng đã lấp,|chữ nào cũng rõ?", "Có tránh tự bảo mình đúng,|sai, kể cả nói vòng, không?"],
        no="không", yes="có", out=["câu hỏi, mệnh lệnh", "x + 1 = 3, một số lớn", "Câu này sai."],
        st="mệnh đề", tray="Chưa biết ngăn nào? Vậy thì đợi trong khay."),
}
WOOD, DARK, GREEN = "#c9a36b", "#8a6236", "#2f6b4a"


def lines(s, x, y, words, **how):
    for i, part in enumerate(words.split("|")):
        s.text(x, y + i * 19, part, **how)


def guard(x, y, s=1.0, look=1, arm=None):
    """Vernaxa: short, with a long green coat, a cap and a whistle on a string."""
    top = y - 112 * s
    return person(("officer", dict(h=112, coat=GREEN, hair="#5a3a22")), x, y, s, look, arm) + (
        f'<path d="M{x - 5 * look} {top + 34 * s} L{x + 3 * look} {top + 58 * s} L{x + 9 * look} {top + 35 * s}" fill="none" stroke="#fff" stroke-width="1.5"/>'
        f'<circle cx="{x + 3 * look}" cy="{top + 60 * s}" r="4" fill="#e3b23c"/>')


def house(t, num):
    s, g = Sheet(700, 300), 250
    s.line(0, g, 700, g, GREY, 2)
    s.rect(24, 110, 150, 140, "#efe3cd", INK, 1.5)
    s.poly([(12, 112), (99, 52), (186, 112)], "#a8492e", INK, 1.5)
    s.rect(136, 48, 18, 38, "#a8492e", INK, 1.5)
    for x, y, r in ((150, 36, 7), (160, 24, 9), (176, 14, 10)):
        s.dot(x, y, "#d9d9d9", r)
    s.rect(34, 126, 130, 74, "#fff", INK, 1.5, r=3)
    s.text(99, 146, t["board"][0], bold=True, size=15)
    s.text(99, 167, t["board"][1], size=14)
    s.text(99, 187, t["board"][2], size=14)
    s.add(person("alice", 222, g, look=1), person("oliver", 282, g, look=1, arm=5))
    s.rect(330, 150, 100, 100, WOOD, INK, 2, r=4)
    s.rect(326, 150, 108, 12, "#dcbb87", INK, 1.5, r=3)
    s.rect(350, 176, 60, 7, INK, r=2)
    for y in (197, 218):
        s.line(332, y, 428, y, DARK, 1.5)
    s.rect(352, 232, 56, 14, DARK, INK, 1.2, r=2)
    s.path("M364 148a16 16 0 0 1 32 0z", "#e3b23c", INK, 1.5)
    s.dot(380, 129, INK, 3)
    s.add(guard(474, g, look=-1, arm=-20))
    s.rect(528, 150, 14, 100, "#fff", INK, 1.5)
    s.rect(516, 164, 176, 13, "#fff", INK, 1.5, r=5)
    for x in (560, 610, 660):
        s.rect(x, 164, 18, 13, ORANGE)
    for x in range(560, 700, 26):
        s.line(x, 262, x + 12, 262, DARK, 5)
    s.line(552, 256, 700, 256, INK, 2.5)
    s.text(380, 272, t["box"], size=15)
    s.text(474, 272, t["guard"], size=15)
    s.text(616, 152, t["bar"], size=15)
    return s


def slips(t, num):
    s = Sheet(700, 292)
    for i, (words, why) in enumerate(zip(t["put"], t["why"], strict=True)):
        y, good = 14 + i * 54, i > 2
        s.rect(16, y, 270, 42, "#fff", INK, 1.5, r=3)
        s.text(151, y + 27, words, size=15, italic=i > 0)
        s.arrow(294, y + 21, 340, y + 21, INK, 2)
        s.text(424, y + 26, why, size=15)
        s.arrow(508, y + 21, 552, y + 21, BLUE if good else ORANGE, 2.5, dash="" if good else "6 5")
        if good:
            s.rect(560, y, 126, 42, WOOD, INK, 1.5, r=4)
            s.text(623, y + 27, t["true"] if i == 3 else t["false"], bold=True)
        else:
            s.text(623, y + 27, t["back"])
    return s


def sums(t, num):
    s, base, u = Sheet(700, 322), 268, 7.6
    for i, (n, (p, q)) in enumerate(EVENS.items()):
        x = 24 + i * 46
        s.rect(x, base - p * u, 34, p * u - 1, BLUE, opacity=.85)
        s.rect(x, base - n * u, 34, q * u - 1, ORANGE, opacity=.55)
        s.text(x + 17, base - p * u / 2 + 5, p, "#fff", size=15, bold=True)
        s.text(x + 17, base - p * u - q * u / 2 + 5, q, size=15, bold=True)
        s.text(x + 17, base + 21, n, size=15)
    s.line(16, base, 690, base, INK, 1.5)
    x = 24 + 12 * 46
    s.rect(x, base - 28 * u, 34, 28 * u, "none", GREY, 1.5)
    s.text(x + 17, base - 100, "?", size=22, bold=True)
    s.text(x + 17, base + 21, 28, size=15)
    s.text(x + 90, base - 100, "?", size=22, bold=True, colour=GREY)
    s.text(x + 62, base - 28 * u - 14, t["next"], size=15)
    s.rect(24, 16, 14, 14, BLUE, opacity=.85)
    s.text(44, 28, t["first"], at="start", size=15)
    s.rect(24, 40, 14, 14, ORANGE, opacity=.55)
    s.text(44, 52, t["second"], at="start", size=15)
    s.text(350, 312, " ,  ".join(f"{n} = {p} + {q}" for n, (p, q) in list(EVENS.items())[:4]), size=15)
    return s


def hole(t, num):
    s = Sheet(700, 246)
    s.text(140, 34, t["hole"], bold=True)
    s.rect(28, 84, 224, 64, "#fff", INK, 2, r=5)
    s.rect(50, 96, 44, 40, "#fff", ORANGE, 2.5, r=6)
    s.text(72, 122, "x", italic=True, size=20)
    s.text(168, 123, "+  1  =  3", size=22)
    s.text(402, 34, t["put_in"], bold=True, size=15)
    s.text(620, 34, t["value"], bold=True, size=15)
    for i, (x, ok) in enumerate(HOLE.items()):
        y = 52 + i * 62
        s.arrow(262, 116, 366, y + 22, GREY, 2)
        s.rect(378, y, 48, 44, ORANGE, r=6, opacity=.25)
        s.text(402, y + 29, x, size=20, bold=True)
        s.text(512, y + 29, f"{x} + 1 = 3", size=18)
        s.rect(596, y, 48, 44, BLUE if ok else "#fff", INK, 1.5, r=4)
        s.text(620, y + 29, t["t"] if ok else t["f"], "#fff" if ok else INK, size=18, bold=True)
    return s


def loop(t, num):
    s = Sheet(700, 300)
    for x, words in ((30, t["true"]), (520, t["false"])):
        s.rect(x, 104, 150, 92, WOOD, INK, 2, r=6)
        s.rect(x + 14, 118, 122, 64, "#dcbb87", INK, 1.2, r=3)
        s.text(x + 75, 156, words, bold=True, size=18)
    s.rect(248, 130, 204, 40, "#fff", INK, 1.5, r=3)
    s.text(350, 156, t["liar"], italic=True)
    s.path("M112 98 C180 40 500 40 574 88", stroke=INK, width=2.5)
    s.arrow(574, 88, 588, 99, INK, 2.5)
    s.path("M588 202 C520 262 200 262 126 212", stroke=INK, width=2.5)
    s.arrow(126, 212, 112, 201, INK, 2.5)
    lines(s, 350, 82, t["so_false"], size=15)
    lines(s, 350, 210, t["so_true"], size=15)
    return s


def needs(t, num):
    s = Sheet(700, 470)
    for i, (q, out) in enumerate(zip(t["q"], t["out"], strict=True)):
        y = 14 + i * 98
        s.rect(40, y, 230, 62, SAND, INK, 1.5, r=9)
        lines(s, 155, y + 27, q, bold=True, size=15)
        s.arrow(274, y + 31, 390, y + 31, ORANGE, 2.5, dash="6 5")
        s.text(330, y + 22, t["no"], size=15)
        s.text(400, y + 36, out, at="start", italic=True, size=15)
        s.arrow(155, y + 64, 155, y + 95, INK, 2.5)
        s.text(166, y + 85, t["yes"], at="start", size=15)
    s.rect(80, 308, 150, 42, BLUE, INK, 1.5, r=9, opacity=.2)
    s.text(155, 334, t["st"], bold=True)
    for x, words in ((52, t["true"]), (168, t["false"])):
        s.arrow(155, 352, x + 45, 384, INK, 2)
        s.rect(x, 388, 90, 38, WOOD, INK, 1.5, r=4)
        s.text(x + 45, 413, words, bold=True)
    s.rect(300, 388, 386, 38, "#fff", GREY, 1.5, r=4)
    s.text(493, 412, t["tray"], size=14)
    s.path("M97 428 V448 H440", stroke=GREY, extra='stroke-dasharray="5 5"')
    s.path("M213 428 V448", stroke=GREY, extra='stroke-dasharray="5 5"')
    s.arrow(440, 448, 440, 430, GREY, 2)
    s.add(cat(640, 380, .75))
    return s


def draw(lang, t, num):
    pictures = (house, slips, sums, hole, loop, needs)
    for n, (picture, title) in enumerate(zip(pictures, t["titles"], strict=True), 1):
        picture(t, num).save(f"{n:02d}", lang, title)


if __name__ == "__main__":
    both(draw, TEXT)
