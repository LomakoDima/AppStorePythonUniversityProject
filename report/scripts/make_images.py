"""Report helper (not part of AppStore Manager).

Creates the images used in the report:
  * code images of every Python file of the project (pygments),
  * images of captured console output (text files in report/outputs),
  * simple flowcharts and the UML class diagram (Pillow).

Usage: python -B make_images.py <project_dir>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont
from pygments import highlight
from pygments.formatters import ImageFormatter
from pygments.lexers import PythonLexer

PROJECT = os.path.abspath(sys.argv[1])
REPORT = os.path.join(PROJECT, "report")
IMG = os.path.join(REPORT, "images")
OUT = os.path.join(REPORT, "outputs")
FONTS = "C:/Windows/Fonts/"

CODE_FILES = ["main.py", "data_structures.py", "sorting.py", "searching.py",
              "recursion.py", "models.py", "file.py", "optimization.py",
              "tests.py"]
LINES_PER_IMAGE = 52
CODE_COLUMNS = 84          # every code image gets the same width
CONSOLE_COLUMNS = 96


# ----------------------------------------------------------------- code
def code_images():
    made = {}
    for name in CODE_FILES:
        with open(os.path.join(PROJECT, name), encoding="utf-8") as f:
            lines = f.read().split("\n")
        while lines and lines[-1] == "":
            lines.pop()
        parts = []
        count = -(-len(lines) // LINES_PER_IMAGE)
        step = -(-len(lines) // count)
        for start in range(0, len(lines), step):
            chunk = lines[start:start + step]
            fmt = ImageFormatter(font_name="Consolas", font_size=26,
                                 line_numbers=True,
                                 line_number_start=start + 1,
                                 line_number_bg="#f0f0f0",
                                 line_number_fg="#777777",
                                 style="default", image_pad=14,
                                 line_pad=6)
            # A space on empty lines keeps every line visible.
            text = "\n".join(line if line else " " for line in chunk) + "\n"
            data = highlight(text, PythonLexer(), fmt)
            path = os.path.join(IMG, "code_%s_%d.png"
                                % (name[:-3], len(parts) + 1))
            with open(path, "wb") as f:
                f.write(data)
            pad_to_width(path, CODE_COLUMNS, 26)
            parts.append((path, start + 1, start + len(chunk)))
        made[name] = parts
    return made


def pad_to_width(path, columns, size):
    font = ImageFont.truetype(FONTS + "consola.ttf", size)
    width = int(font.getlength("M") * (columns + 6)) + 28
    img = Image.open(path).convert("RGB")
    if img.width < width:
        background = img.getpixel((img.width - 3, img.height // 2))
        canvas = Image.new("RGB", (width, img.height), background)
        canvas.paste(img, (0, 0))
        img = canvas
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, img.width - 1, img.height - 1],
                   outline="#999999", width=2)
    img.save(path)


# -------------------------------------------------------------- console
def console_image(text_lines, path, columns=CONSOLE_COLUMNS):
    font = ImageFont.truetype(FONTS + "consola.ttf", 24)
    wrapped = []
    for line in text_lines:
        line = line.rstrip("\n")
        if line == "":
            wrapped.append("")
        while line:
            wrapped.append(line[:columns])
            line = line[columns:]
            if line:
                line = "  " + line
    char_w = font.getlength("M")
    line_h = 30
    width = int(char_w * columns) + 40
    max_lines = 58
    count = -(-len(wrapped) // max_lines)
    step = -(-len(wrapped) // count)
    paths = []
    for n, start in enumerate(range(0, len(wrapped), step), 1):
        chunk = wrapped[start:start + step]
        height = line_h * len(chunk) + 36
        img = Image.new("RGB", (width, height), "#f7f7f7")
        draw = ImageDraw.Draw(img)
        for i, line in enumerate(chunk):
            draw.text((20, 18 + i * line_h), line, font=font,
                      fill="#111111")
        draw.rectangle([0, 0, width - 1, height - 1], outline="#999999",
                       width=2)
        part = path if count == 1 else path[:-4] + "_%d.png" % n
        img.save(part)
        paths.append(part)
    return paths


def read_lines(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as f:
        return f.read().split("\n")


def task_part(lines):
    """Return the lines from 'Choose: N' to the menu that is shown again."""
    start = next(i for i, l in enumerate(lines) if l.startswith("Choose: "))
    end = next(i for i in range(start + 1, len(lines))
               if lines[i] == "1. Data structures")
    part = lines[start:end]
    while part and part[-1] == "":
        part.pop()
    return part


def console_images():
    made = {}
    names = sorted(n for n in os.listdir(OUT) if n.endswith(".txt"))
    for name in names:
        lines = read_lines(name)
        if name.startswith(("menu", "case")):
            if name == "menu01_data_structures.txt":
                # first screenshot also shows the start menu
                end = next(i for i in range(15, len(lines))
                           if lines[i] == "1. Data structures")
                part = lines[:end]
                while part and part[-1] == "":
                    part.pop()
                if part and part[0] == "":
                    part = part[1:]
            else:
                part = task_part(lines)
        else:
            part = lines
            while part and part[-1] == "":
                part.pop()
        path = os.path.join(IMG, "out_" + name[:-4] + ".png")
        made[name] = console_image(part, path)
    return made


# ------------------------------------------------------------- drawing
S = 2  # supersampling factor for sharp lines


def fnt(size, bold=False, mono=False):
    if mono:
        return ImageFont.truetype(FONTS + ("consolab.ttf" if bold
                                           else "consola.ttf"), size * S)
    return ImageFont.truetype(FONTS + ("arialbd.ttf" if bold
                                       else "arial.ttf"), size * S)


class Chart:
    """Very small helper for drawing flowcharts with straight lines."""

    def __init__(self, width, height):
        self.img = Image.new("RGB", (width * S, height * S), "white")
        self.d = ImageDraw.Draw(self.img)
        self.nodes = {}
        self.font = fnt(15)

    def node(self, key, kind, text, x, y, w=230, h=50):
        self.nodes[key] = (kind, x, y, w, h)
        X, Y, W, H = x * S, y * S, w * S, h * S
        box = [X - W / 2, Y - H / 2, X + W / 2, Y + H / 2]
        if kind == "term":
            self.d.rounded_rectangle(box, radius=H / 2, outline="black",
                                     width=2 * S, fill="#eeeeee")
        elif kind == "proc":
            self.d.rectangle(box, outline="black", width=2 * S, fill="white")
        elif kind == "dec":
            pts = [(X, Y - H / 2), (X + W / 2, Y), (X, Y + H / 2),
                   (X - W / 2, Y)]
            self.d.polygon(pts, outline="black", width=2 * S, fill="white")
        lines = text.split("\n")
        lh = 19 * S
        top = Y - lh * len(lines) / 2
        for i, line in enumerate(lines):
            tw = self.d.textlength(line, font=self.font)
            self.d.text((X - tw / 2, top + i * lh + 1 * S), line,
                        font=self.font, fill="black")

    def p(self, key, side):
        kind, x, y, w, h = self.nodes[key]
        return {"top": (x, y - h / 2), "bottom": (x, y + h / 2),
                "left": (x - w / 2, y), "right": (x + w / 2, y)}[side]

    def edge(self, points, label=None, label_at=0, arrow=True):
        pts = []
        for pt in points:
            if isinstance(pt, tuple) and isinstance(pt[0], str):
                pt = self.p(*pt)
            pts.append((pt[0] * S, pt[1] * S))
        self.d.line(pts, fill="black", width=2 * S, joint="curve")
        if arrow:
            (x1, y1), (x2, y2) = pts[-2], pts[-1]
            a = 9 * S
            if x1 == x2:
                sgn = 1 if y2 > y1 else -1
                tri = [(x2, y2), (x2 - a / 2, y2 - sgn * a),
                       (x2 + a / 2, y2 - sgn * a)]
            else:
                sgn = 1 if x2 > x1 else -1
                tri = [(x2, y2), (x2 - sgn * a, y2 - a / 2),
                       (x2 - sgn * a, y2 + a / 2)]
            self.d.polygon(tri, fill="black")
        if label:
            (x1, y1), (x2, y2) = pts[label_at], pts[label_at + 1]
            lf = fnt(14, bold=True)
            if x1 == x2:
                pos = (x1 + 6 * S, y1 + 4 * S if y2 > y1 else y1 - 22 * S)
            else:
                pos = (x1 + 8 * S if x2 > x1 else x1 - 34 * S, y1 - 22 * S)
            self.d.text(pos, label, font=lf, fill="black")

    def save(self, path):
        w, h = self.img.size
        self.img.resize((w // S * 1, h // S * 1), Image.LANCZOS)
        self.img.save(path)


def p_of(c, key, side):
    return c.p(key, side)


def chart_selection_sort(path):
    c = Chart(900, 1240)
    x = 330
    c.node("start", "term", "Start: selection_sort(apps)", x, 40, 260, 44)
    c.node("init", "proc", "comparisons = 0, swaps = 0\ni = 0", x, 125)
    c.node("d1", "dec", "i < len(apps) - 1 ?", x, 225, 260, 80)
    c.node("best", "proc", "best = i\nj = i + 1", x, 330)
    c.node("d2", "dec", "j < len(apps) ?", x, 430, 240, 80)
    c.node("cmp", "proc", "comparisons += 1", x, 530, 230, 44)
    c.node("d3", "dec", "apps[j] better than\napps[best] ? *", x, 640, 260,
           96)
    c.node("bj", "proc", "best = j", x + 270, 640, 140, 44)
    c.node("jinc", "proc", "j = j + 1", x, 745, 230, 44)
    c.node("d4", "dec", "best != i ?", x, 865, 220, 76)
    c.node("swap", "proc", "swap apps[i], apps[best]\nswaps += 1", x, 965)
    c.node("iinc", "proc", "i = i + 1", x, 1055, 230, 44)
    c.node("ret", "proc", "return comparisons, swaps", x, 1140, 260, 44)
    c.node("end", "term", "End", x, 1205, 140, 40)
    c.edge([("start", "bottom"), ("init", "top")])
    c.edge([("init", "bottom"), ("d1", "top")])
    c.edge([("d1", "bottom"), ("best", "top")], "Yes")
    c.edge([("best", "bottom"), ("d2", "top")])
    c.edge([("d2", "bottom"), ("cmp", "top")], "Yes")
    c.edge([("cmp", "bottom"), ("d3", "top")])
    c.edge([("d3", "right"), ("bj", "left")], "Yes")
    c.edge([("bj", "bottom"), (x + 270, 745), ("jinc", "right")])
    c.edge([("d3", "bottom"), ("jinc", "top")], "No")
    # inner loop back to d2
    c.edge([("jinc", "left"), (x - 190, 745), (x - 190, 430),
            ("d2", "left")])
    # d2 "No" goes to d4
    c.edge([("d2", "right"), (x + 420, 430), (x + 420, 795), (x, 795),
            ("d4", "top")], "No")
    c.edge([("d4", "bottom"), ("swap", "top")], "Yes")
    c.edge([("swap", "bottom"), ("iinc", "top")])
    c.edge([("d4", "right"), (x + 200, 865), (x + 200, 1055),
            ("iinc", "right")], "No")
    # outer loop back to d1
    c.edge([("iinc", "left"), (x - 250, 1055), (x - 250, 225),
            ("d1", "left")])
    c.edge([("d1", "right"), (x + 480, 225), (x + 480, 1140),
            ("ret", "right")], "No")
    c.edge([("ret", "bottom"), ("end", "top")])
    note = ("* better = higher rating, or the same rating\n"
            "  and more downloads")
    c.d.multiline_text((560 * S, 1170 * S), note, font=fnt(13), fill="black")
    c.save(path)


def chart_linear_search(path):
    c = Chart(760, 720)
    x = 300
    c.node("start", "term", "Start: linear_search(apps, word)", x, 40, 290,
           44)
    c.node("init", "proc", "result = []\ncomparisons = 0", x, 125)
    c.node("d1", "dec", "next app in apps ?", x, 230, 250, 80)
    c.node("cmp", "proc", "comparisons += 1", x, 335, 230, 44)
    c.node("d2", "dec", "word.lower() in\napp[1].lower() ?", x, 440, 250,
           90)
    c.node("add", "proc", "result.append(app)", x + 0, 555, 230, 44)
    c.node("ret", "proc", "return result, comparisons", x + 0, 640, 270, 44)
    c.edge([("start", "bottom"), ("init", "top")])
    c.edge([("init", "bottom"), ("d1", "top")])
    c.edge([("d1", "bottom"), ("cmp", "top")], "Yes")
    c.edge([("cmp", "bottom"), ("d2", "top")])
    c.edge([("d2", "bottom"), ("add", "top")], "Yes")
    c.edge([("add", "left"), (x - 200, 555), (x - 200, 230),
            ("d1", "left")])
    c.edge([("d2", "left"), (x - 200, 440)], "No", arrow=False)
    c.edge([("d1", "right"), (x + 260, 230), (x + 260, 640),
            ("ret", "right")], "No")
    c.node("end", "term", "End", x + 0, 700, 120, 36)
    c.edge([("ret", "bottom"), ("end", "top")])
    c.save(path)


def chart_binary_search(path):
    c = Chart(860, 860)
    x = 330
    c.node("start", "term", "Start: binary_search(apps, app_id)", x, 40,
           310, 44)
    c.node("init", "proc", "left = 0, right = len(apps) - 1\n"
           "comparisons = 0", x, 125, 290, 54)
    c.node("d1", "dec", "left <= right ?", x, 230, 230, 76)
    c.node("mid", "proc", "mid = (left + right) // 2\ncomparisons += 1",
           x, 335, 260, 54)
    c.node("d2", "dec", "apps[mid][0] ==\napp_id ?", x, 445, 230, 90)
    c.node("found", "proc", "return apps[mid],\ncomparisons", x + 290, 445,
           190, 54)
    c.node("d3", "dec", "apps[mid][0] <\napp_id ?", x, 570, 230, 90)
    c.node("left", "proc", "left = mid + 1", x, 680, 200, 44)
    c.node("right", "proc", "right = mid - 1", x + 290, 680, 190, 44)
    c.node("none", "proc", "return None, comparisons", x, 790, 260, 44)
    c.edge([("start", "bottom"), ("init", "top")])
    c.edge([("init", "bottom"), ("d1", "top")])
    c.edge([("d1", "bottom"), ("mid", "top")], "Yes")
    c.edge([("mid", "bottom"), ("d2", "top")])
    c.edge([("d2", "right"), ("found", "left")], "Yes")
    c.edge([("d2", "bottom"), ("d3", "top")], "No")
    c.edge([("d3", "bottom"), ("left", "top")], "Yes")
    c.edge([("d3", "right"), (x + 290, 570), ("right", "top")], "No")
    c.edge([("left", "left"), (x - 210, 680)], arrow=False)
    c.edge([("right", "bottom"), (x + 290, 730), (x - 210, 730),
            (x - 210, 230), ("d1", "left")])
    c.edge([("d1", "right"), (x + 440, 230), (x + 440, 790),
            ("none", "right")], "No")
    c.save(path)


def chart_recursive_search(path):
    c = Chart(900, 760)
    x = 330
    c.node("start", "term", "Start: recursive_search(apps,\n"
           "app_id, left, right)", x, 45, 300, 60)
    c.node("d1", "dec", "left > right ?", x, 150, 230, 76)
    c.node("base1", "proc", "return None, 0\n(base case)", x + 290, 150,
           190, 54)
    c.node("mid", "proc", "mid = (left + right) // 2", x, 250, 260, 44)
    c.node("d2", "dec", "apps[mid][0] ==\napp_id ?", x, 355, 230, 90)
    c.node("base2", "proc", "return apps[mid], 1\n(base case)", x + 290,
           355, 190, 54)
    c.node("d3", "dec", "apps[mid][0] <\napp_id ?", x, 480, 230, 90)
    c.node("rr", "proc", "result, comparisons =\nrecursive_search(apps,"
           "\napp_id, mid + 1, right)", x - 170, 610, 250, 72)
    c.node("rl", "proc", "result, comparisons =\nrecursive_search(apps,"
           "\napp_id, left, mid - 1)", x + 170, 610, 250, 72)
    c.node("ret", "proc", "return result, comparisons + 1", x, 715, 300, 44)
    c.edge([("start", "bottom"), ("d1", "top")])
    c.edge([("d1", "right"), ("base1", "left")], "Yes")
    c.edge([("d1", "bottom"), ("mid", "top")], "No")
    c.edge([("mid", "bottom"), ("d2", "top")])
    c.edge([("d2", "right"), ("base2", "left")], "Yes")
    c.edge([("d2", "bottom"), ("d3", "top")], "No")
    c.edge([("d3", "left"), (x - 170, 480), ("rr", "top")], "Yes")
    c.edge([("d3", "right"), (x + 170, 480), ("rl", "top")], "No")
    c.edge([("rr", "bottom"), (x - 170, 665), (x - 60, 665),
            (x - 60, 693)])
    c.edge([("rl", "bottom"), (x + 170, 665), (x + 60, 665),
            (x + 60, 693)])
    c.save(path)


def chart_forecast(path):
    c = Chart(760, 380)
    x = 260
    c.node("start", "term", "Start: forecast(downloads, months)", x, 40,
           310, 44)
    c.node("d1", "dec", "months <= 0 ?", x, 150, 220, 80)
    c.node("base", "proc", "return downloads\n(base case)", x + 290, 150,
           200, 54)
    c.node("rec", "proc", "return forecast(downloads, months - 1) * 1.15\n"
           "(recursive case)", x, 280, 400, 58)
    c.edge([("start", "bottom"), ("d1", "top")])
    c.edge([("d1", "right"), ("base", "left")], "Yes")
    c.edge([("d1", "bottom"), ("rec", "top")], "No")
    c.save(path)


def chart_most_downloaded(path):
    c = Chart(820, 640)
    x = 280
    c.node("start", "term", "Start: most_downloaded(apps, index)", x, 40,
           320, 44)
    c.node("d0", "dec", "index < 0 ?", x, 140, 200, 72)
    c.node("none", "proc", "return None", x + 280, 140, 170, 44)
    c.node("d1", "dec", "index == 0 ?", x, 250, 200, 72)
    c.node("base", "proc", "return apps[0]\n(base case)", x + 280, 250, 170,
           54)
    c.node("rec", "proc", "best = most_downloaded(apps, index - 1)\n"
           "(recursive case)", x, 355, 380, 54)
    c.node("d2", "dec", "apps[index][4] >\nbest[4] ?", x, 470, 230, 90)
    c.node("cur", "proc", "return apps[index]", x + 280, 470, 190, 44)
    c.node("best", "proc", "return best", x, 585, 170, 44)
    c.edge([("start", "bottom"), ("d0", "top")])
    c.edge([("d0", "right"), ("none", "left")], "Yes")
    c.edge([("d0", "bottom"), ("d1", "top")], "No")
    c.edge([("d1", "right"), ("base", "left")], "Yes")
    c.edge([("d1", "bottom"), ("rec", "top")], "No")
    c.edge([("rec", "bottom"), ("d2", "top")])
    c.edge([("d2", "right"), ("cur", "left")], "Yes")
    c.edge([("d2", "bottom"), ("best", "top")], "No")
    c.save(path)


def uml(path):
    W, H = 1000, 640
    img = Image.new("RGB", (W * S, H * S), "white")
    d = ImageDraw.Draw(img)
    title_f = fnt(17, bold=True, mono=True)
    f = fnt(14, mono=True)

    def box(x, y, w, name, attrs, methods):
        lh = 21
        h_name = 36
        h_attr = lh * len(attrs) + 14
        h_meth = lh * len(methods) + 14
        h = h_name + h_attr + h_meth
        X, Y, Wd = x * S, y * S, w * S
        d.rectangle([X, Y, X + Wd, Y + h * S], outline="black",
                    width=2 * S, fill="white")
        d.rectangle([X, Y, X + Wd, Y + h_name * S], outline="black",
                    width=2 * S, fill="#eeeeee")
        tw = d.textlength(name, font=title_f)
        d.text((X + (Wd - tw) / 2, Y + 8 * S), name, font=title_f,
               fill="black")
        d.line([X, Y + (h_name + h_attr) * S, X + Wd,
                Y + (h_name + h_attr) * S], fill="black", width=2 * S)
        for i, a in enumerate(attrs):
            d.text((X + 10 * S, Y + (h_name + 7 + i * lh) * S), a, font=f,
                   fill="black")
        for i, m in enumerate(methods):
            d.text((X + 10 * S, Y + (h_name + h_attr + 7 + i * lh) * S), m,
                   font=f, fill="black")
        return (x, y, w, h)

    app = box(40, 30, 420, "App",
              ["# _id: int", "# _name: str", "# _category: str",
               "# _rating: float", "# _downloads: int", "# _price: float",
               "# _version: str = \"1.0\"", "# _rating_count: int = 1"],
              ["+ __init__(app_id, name, category,",
               "           rating, downloads, price)",
               "+ __str__(): str", "+ update_version(new_version)",
               "+ add_rating(stars)", "+ revenue(): float"])
    store = box(560, 30, 400, "AppStore",
                ["+ apps: dict {app_id: App}"],
                ["+ __init__()", "+ add(app)", "+ remove(app_id)",
                 "+ find(app_id): App | None", "+ free_apps(): list",
                 "+ records(): list of tuples",
                 "+ top_charts(category, n): list"])
    paid = box(40, 470, 420, "PaidApp",
               ["# _in_app_purchases: int = 0"],
               ["+ __init__(app_id, name, category,",
                "           rating, downloads, price)",
                "+ revenue(): float   (overridden)"])
    # inheritance: PaidApp -> App (hollow triangle at App)
    ax, ay, aw, ah = app
    px, py, pw, ph = paid
    cx = (ax + aw / 2) * S
    top = (ay + ah) * S
    tri_h = 18 * S
    d.line([cx, py * S, cx, top + tri_h], fill="black", width=2 * S)
    d.polygon([(cx, top), (cx - 11 * S, top + tri_h),
               (cx + 11 * S, top + tri_h)], outline="black", width=2 * S,
              fill="white")
    d.text((cx + 16 * S, (top / S + 40) * S), "inherits", font=fnt(13),
           fill="black")
    # aggregation: AppStore <>---- App
    sx, sy, sw, sh = store
    y_line = (sy + 120) * S
    dia_x = sx * S
    d.polygon([(dia_x, y_line), (dia_x - 14 * S, y_line - 8 * S),
               (dia_x - 28 * S, y_line), (dia_x - 14 * S, y_line + 8 * S)],
              outline="black", width=2 * S, fill="white")
    d.line([(ax + aw) * S, y_line, dia_x - 28 * S, y_line], fill="black",
           width=2 * S)
    d.text(((ax + aw) * S + 6 * S, y_line - 26 * S), "0..*", font=fnt(13),
           fill="black")
    d.text(((ax + aw) * S + 6 * S, y_line + 8 * S), "stores", font=fnt(13),
           fill="black")
    legend = "#  protected attribute      +  public method"
    d.text((560 * S, 470 * S), legend, font=fnt(13), fill="black")
    d.text((560 * S, 495 * S), "create_store(apps) is a module function",
           font=fnt(13), fill="black")
    d.text((560 * S, 517 * S), "in models.py that builds an AppStore.",
           font=fnt(13), fill="black")
    img.save(path)


def main():
    code = code_images()
    console = console_images()
    chart_selection_sort(os.path.join(IMG, "flow_selection_sort.png"))
    chart_linear_search(os.path.join(IMG, "flow_linear_search.png"))
    chart_binary_search(os.path.join(IMG, "flow_binary_search.png"))
    chart_recursive_search(os.path.join(IMG, "flow_recursive_search.png"))
    chart_forecast(os.path.join(IMG, "flow_forecast.png"))
    chart_most_downloaded(os.path.join(IMG, "flow_most_downloaded.png"))
    uml(os.path.join(IMG, "uml_classes.png"))
    for name, parts in code.items():
        print(name, [(os.path.basename(p), a, b) for p, a, b in parts])
    for name, paths in console.items():
        print(name, [os.path.basename(p) for p in paths])


if __name__ == "__main__":
    main()
