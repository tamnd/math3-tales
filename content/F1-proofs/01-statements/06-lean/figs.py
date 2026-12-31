"""The pictures of tale 1.6. Run: uv run tools/tales.py figs F1/01-06"""
from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both

TEXT = {
    "en": dict(
        titles=["A small window with a grille, a clerk behind it, and a gate with a sign", "A line of Lean on a paper, with the names of its four parts",
                "A pair with two halves, and a new pair with the halves changed", "Two machines, one after the other, inside a large frame", "Two lists: what the clerk checks and what people check", "The map of tale 1.6"],
        gate=["Only for|travellers who|can say why."], yes="yes", no="no", parts=["keyword", "name", "claim", "proof"], colon="after the colon", sign="after :=",
        half=["proof of p", "proof of q"], old="h, a proof of p and q", new="the new pair, a proof of q and p",
        into="hp", inw="the points|are stuck", machine=["hpq", "hnq"], mid="the lamp|burns", out="contra-|diction", whole="the machine for \"not p\": the points are not stuck",
        who=["The clerk", "People"], clerk=["Is each step allowed?", "Does the proof prove", "exactly this claim?"], people=["Are the given things true?", "Does the claim say", "what we mean?", "Why is it true?"],
        chain="a proof, step by step", check="the clerk says yes", valid="the claim follows|from the given things", seen="people have looked:|signs true, lamp dark", end="the train leaves from platform 2"),
    "vi": dict(
        titles=["Ô cửa nhỏ có song sắt, người thư ký ngồi sau, và cánh cổng có tấm biển", "Một dòng Lean trên giấy, có tên của bốn phần",
                "Một cặp có hai nửa, và cặp mới với hai nửa đổi chỗ", "Hai cỗ máy nối tiếp nhau trong một khung lớn", "Hai danh sách: việc của người thư ký và việc của con người", "Bản đồ của chuyện 1.6"],
        gate=["Chỉ dành cho|hành khách|nói được vì sao."], yes="được", no="không", parts=["từ khóa", "tên", "khẳng định", "chứng minh"], colon="sau dấu hai chấm", sign="sau dấu :=",
        half=["chứng minh của p", "chứng minh của q"], old="h, chứng minh của p và q", new="cặp mới, chứng minh của q và p",
        into="hp", inw="ghi kẹt", machine=["hpq", "hnq"], mid="đèn sáng", out="mâu|thuẫn", whole="cỗ máy cho \"không p\": ghi không kẹt",
        who=["Người thư ký", "Con người"], clerk=["Mọi bước có đúng quy tắc không?", "Có chứng minh đúng", "khẳng định này không?"], people=["Các tiền đề có đúng không?", "Khẳng định có nói", "đúng ý mình không?", "Vì sao điều ấy đúng?"],
        chain="chứng minh, từng bước một", check="người thư ký nói \"được\"", valid="khẳng định suy ra được|từ các tiền đề", seen="con người đã xem:|biển đúng, đèn tắt", end="tàu chạy từ sân ga số 2"),
}
WOOD, DARK, GREEN = "#c9a36b", "#8a6236", "#2f6b4a"


def lines(s, x, y, words, step=20, **how):
    parts = words.split("|")
    for i, part in enumerate(parts):
        s.text(x, y + i * step - (len(parts) - 1) * step / 2, part, **{"size": 15, **how})


def paper(s, x, y, w, h, rows=3):
    s.rect(x, y, w, h, "#fff", INK, 1.2)
    for i in range(rows):
        s.line(x + 5, y + 8 + i * 8, x + w - (5 if i < rows - 1 else 14), y + 8 + i * 8, GREY, 1.5)


def window(t, num):
    s, g = Sheet(700, 330), 296
    s.rect(0, 0, 700, 296, "#e9e2d2")
    s.rect(0, 296, 700, 34, "#c9bfa9")
    s.rect(256, 54, 190, 150, "#8d7a5e", INK, 3)
    s.rect(264, 62, 174, 134, "#f7e6b0", INK, 1)
    s.path("M312 196c0-40 16-54 40-54s40 14 40 54z", "#4a4f63", INK, 1.5)
    s.dot(352, 116, "#f1c9a3", 24)
    s.path("M328 112c2-34 46-34 48 0c-10-14-36-16-48 0z", "#8a8a8a", INK, 1)
    for k in (-1, 1):
        s.ring(352 + 9 * k, 117, 7, 7, INK, 1.5, dash="")
        s.dot(352 + 9 * k, 117, INK, 2)
    s.line(346, 130, 358, 130, INK, 2)
    for x in range(286, 436, 26):
        s.line(x, 62, x, 176, "#444", 4)
    s.rect(244, 202, 214, 12, WOOD, INK, 1.5)
    paper(s, 300, 176, 40, 28)
    s.path("M480 70h64a10 10 0 0 1 10 10v30a10 10 0 0 1-10 10h-60l-22 14l8-22v-32a10 10 0 0 1 10-10z", "#fff", INK, 1.5)
    s.text(512, 102, t["no"], bold=True, size=17)
    s.rect(570, 60, 10, 236, DARK, INK, 1)
    s.rect(684, 60, 10, 236, DARK, INK, 1)
    for x in range(592, 684, 18):
        s.line(x, 150, x, 292, "#555", 4)
    s.line(580, 160, 684, 160, "#555", 4)
    s.line(580, 270, 684, 270, "#555", 4)
    s.rect(566, 62, 132, 76, "#fff", INK, 2, r=4)
    lines(s, 632, 106, t["gate"][0], size=15)
    s.add(person("alice", 196, g + 10, look=1, arm=20), person("oliver", 104, g + 10, look=1, arm=5), cat(500, g + 10, .8, look=-1))
    paper(s, 226, 224, 30, 24, 2)
    return s


def telegram(t, num):
    s = Sheet(700, 216)
    s.rect(14, 70, 672, 62, "#fffdf4", INK, 2, r=4)
    x = 34
    spots = []
    for words, w, colour in (("theorem", 100, GREY), ("two_plus_two", 166, BLUE), (":", 20, None), ("2 + 2 = 4", 124, ORANGE), (":=", 34, None), ("rfl", 60, GREEN)):
        if colour:
            s.rect(x, 84, w, 34, colour, None, r=6, opacity=.2)
            spots.append((x + w / 2, colour))
        s.text(x + w / 2, 108, words, bold=True, size=20)
        x += w + 20
    for i, ((cx, _), words) in enumerate(zip(spots, t["parts"], strict=True)):
        s.line(cx, 58, cx, 80, INK, 1.5)
        s.text(cx, 48, words, size=17, bold=True)
        if i > 1:
            s.line(cx, 122, cx, 154, INK, 1.5)
            s.text(cx, 172, t["colon"] if i == 2 else t["sign"], size=15, italic=True)
    return s


def pair(t, num):
    s = Sheet(700, 310)
    for y, names, order, words in ((44, ("h.1", "h.2"), (0, 1), t["old"]), (214, ("h.2", "h.1"), (1, 0), t["new"])):
        s.text(350, y - 14, words, bold=True)
        s.rect(130, y, 440, 74, "#fff", INK, 2, r=12)
        for i, (name, k) in enumerate(zip(names, order, strict=True)):
            x = 138 + i * 216
            s.rect(x, y + 8, 208, 58, (BLUE, ORANGE)[k], None, r=8, opacity=.22)
            s.text(x + 104, y + 32, name, bold=True, size=17)
            s.text(x + 104, y + 55, t["half"][k], size=15)
    s.arrow(200, 122, 500, 166, BLUE, 3)
    s.arrow(500, 122, 200, 166, ORANGE, 3)
    return s


def machines(t, num):
    s = Sheet(700, 252)
    s.rect(130, 36, 436, 170, GREEN, GREEN, 2, r=14, opacity=.1)
    s.text(348, 234, t["whole"], bold=True)
    for x, name, words in ((168, t["machine"][0], "p → q"), (424, t["machine"][1], "¬q")):
        s.rect(x, 74, 112, 84, WOOD, INK, 2, r=8)
        s.rect(x + 10, 62, 22, 12, DARK, INK, 1.5)
        s.dot(x + 92, 90, "#e3b23c", 7)
        s.dot(x + 74, 90, "#c0392b", 5)
        s.text(x + 56, 122, name, bold=True, size=19)
        s.text(x + 56, 146, words, size=17)
    s.arrow(92, 116, 162, 116, INK, 3)
    s.text(52, 98, t["into"], bold=True, size=17)
    lines(s, 52, 142, t["inw"])
    s.arrow(284, 116, 418, 116, INK, 3)
    lines(s, 350, 92 if "|" in t["mid"] else 102, t["mid"])
    s.text(350, 142, "hpq hp", bold=True, size=17)
    s.arrow(540, 116, 604, 116, INK, 3)
    lines(s, 652, 122, t["out"], bold=True)
    return s


def work(t, num):
    s = Sheet(700, 260)
    for i, (head, rows, colour) in enumerate(((t["who"][0], t["clerk"], BLUE), (t["who"][1], t["people"], ORANGE))):
        x = 14 + i * 344
        s.rect(x, 14, 328, 232, colour, INK, 1.6, r=12, opacity=.15)
        s.text(x + 164, 46, head, bold=True, size=18)
        groups = ((0,), (1, 2)) if i == 0 else ((0,), (1, 2), (3,))
        y = 92
        for part in groups:
            s.rect(x + 18, y - 14, 18, 18, "#fff", INK, 1.6, r=3)
            s.path(f"M{x + 22} {y - 6}l4 5l8-11", stroke=colour, width=3)
            for k in part:
                s.text(x + 48, y, rows[k], at="start", size=16)
                y += 24
            y += 22
    return s


def road(t, num):
    s = Sheet(700, 372)
    s.rect(30, 14, 290, 48, SAND, INK, 1.8, r=10)
    s.text(175, 44, t["chain"], bold=True)
    s.arrow(175, 64, 175, 96, INK, 2)
    s.rect(30, 100, 290, 48, "#fff", INK, 1.8, r=10)
    s.text(175, 130, t["check"], bold=True)
    s.arrow(175, 150, 175, 182, INK, 2)
    s.rect(30, 186, 290, 68, BLUE, INK, 1.8, r=10, opacity=.18)
    lines(s, 175, 226, t["valid"], bold=True)
    s.rect(390, 186, 280, 68, ORANGE, INK, 1.8, r=10, opacity=.18)
    lines(s, 530, 226, t["seen"], bold=True)
    s.rect(180, 308, 340, 50, BLUE, INK, 2, r=10, opacity=.2)
    s.text(350, 339, t["end"], bold=True, size=17)
    s.arrow(200, 256, 280, 304, INK, 2)
    s.arrow(505, 256, 430, 304, INK, 2)
    return s


def draw(lang, t, num):
    pictures = (window, telegram, pair, machines, work, road)
    for n, (picture, title) in enumerate(zip(pictures, t["titles"], strict=True), 1):
        picture(t, num).save(f"{n:02d}", lang, title)


if __name__ == "__main__":
    both(draw, TEXT)
