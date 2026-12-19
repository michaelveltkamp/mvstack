"""Render a short code walkthrough from a JSON storyboard."""

import argparse
import json
import re
import textwrap
from difflib import SequenceMatcher
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont
from pygments.lexers import get_lexer_for_filename
from pygments.token import Comment, Keyword, Name, Number, Operator, String
from pygments.util import ClassNotFound

WIDTH, HEIGHT = 1440, 898
DARK, TEXT, GREY = "#10131d", "#e5e9f5", "#a0adc7"
BLUE, GREEN, GOLD, LILAC, PINK = "#92c7ff", "#71e7c4", "#ffcb82", "#bba7ff", "#f29ec2"
ACCENTS = (BLUE, GREEN, GOLD, LILAC)
LEFT = 70


@lru_cache
def font(size, bold=False):
    names = (["Inter_700Bold.ttf", "DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf"]
             if bold else ["DMMono_400Regular.ttf", "DejaVuSansMono.ttf", "consola.ttf", "Menlo.ttc"])
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    raise ValueError("Install DejaVu Sans Mono and DejaVu Sans Bold, then retry.")


def ease(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


def mix(start, end, t):
    return round(start + (end - start) * t)


def tint(color, amount):
    return tuple(mix(a, b, amount) for a, b in zip(
        ImageColor.getrgb(DARK), ImageColor.getrgb(color)))


def header(filename, label, accent):
    frame = Image.new("RGB", (WIDTH, HEIGHT), DARK)
    draw = ImageDraw.Draw(frame)
    for i, color in enumerate(["#6345c5", "#9276e3", LILAC]):
        y = 63 - i * 13
        draw.polygon([(52, y), (74, y-11), (96, y), (74, y+11)], color)
    draw.text((112, 50), "mvstack", TEXT, font(35, True), anchor="lm")
    draw.text((290, 51), "/  " + filename, GREY, font(26), anchor="lm")
    if 290 + font(26).getlength("/  " + filename) + font(29, True).getlength(label) > WIDTH - 100:
        raise ValueError("Shorten the filename or step label.")
    draw.text((WIDTH-56, 50), label, accent, font(29, True), anchor="rm")
    draw.line((52, 100, WIDTH-52, 100), "#2c3548", 2)
    return frame


def syntax(lexer, lines, names):
    rows = [[] for _ in lines]
    row = column = 0
    for _, token, value in lexer.get_tokens_unprocessed("\n".join(lines)):
        for i, part in enumerate(value.split("\n")):
            if i:
                row, column = row + 1, 0
            color = TEXT
            for kind, hue in [(Keyword, LILAC), (Comment, GREY), (Operator, PINK),
                              (Name.Function, BLUE), (String, GREEN), (Number, GOLD)]:
                if token in kind:
                    color = hue
                    break
            if part.strip():
                rows[row].append((column, part, names.get(part, color)))
            column += len(part)
    return rows


def layout(lexer, lines, names, size, x, center):
    face = font(size)
    pitch = round(size * 1.5)
    width = face.getlength("0")
    top = center - (len(lines) - 1) * pitch / 2
    image = Image.new("RGB", (WIDTH, HEIGHT), DARK)
    draw = ImageDraw.Draw(image)
    for row, tokens in enumerate(syntax(lexer, lines, names)):
        for column, word, color in tokens:
            draw.text((round(x + column * width), round(top + row * pitch)),
                      word, color, face, anchor="lm")
    return image, top, pitch


def locations(lines, snippet):
    parts = snippet.splitlines()
    if not parts or not all(parts):
        raise ValueError("Use a nonempty selection without blank lines.")
    pattern = re.escape(parts[0])
    if parts[0][0].isalnum():
        pattern = r"(?<!\w)" + pattern
    if parts[0][-1].isalnum():
        pattern += r"(?!\w)"
    hits = []
    for row, line in enumerate(lines):
        for match in re.finditer(pattern, line):
            col = match.start()
            if all(row + i < len(lines) and lines[row+i].startswith(s, col)
                   for i, s in enumerate(parts)):
                hits.append((row, col))
    return hits


def boxes(lines, snippet, top, pitch, size, left=LEFT, required=True):
    width = font(size).getlength("0")
    parts = snippet.splitlines()
    hits = locations(lines, snippet)
    if required and not hits:
        raise ValueError(f"Cannot locate {snippet!r} in the supplied code.")
    for row, col in hits:
        x = round(left + col * width)
        y = round(top + row * pitch - pitch / 2)
        yield x, y, x + round(max(map(len, parts)) * width), y + pitch * len(parts)


def highlight(image, selections, color):
    result = image.copy()
    draw = ImageDraw.Draw(result)
    for x, y, right, bottom in selections:
        draw.rounded_rectangle((x-4, y+1, right+4, bottom-1), 6,
                               tint(color, .14), tint(color, .65), 2)
        crop = image.crop((x, y+3, right, bottom-3))
        result.paste(crop, (x, y+3), crop.convert("L").point(lambda p: 255 if p > 25 else 0))
    return result


def move_lines(old, new, before, after, pitch, top, dest_top, omit):
    moving = []
    for a, b, count in SequenceMatcher(None, before, after, autojunk=False).get_matching_blocks():
        for i in range(count):
            if not before[a+i].strip():
                continue
            y = round(top + (a+i-.5) * pitch)
            end = round(dest_top + (b+i-.5) * pitch)
            if any(start <= y < stop for _, start, _, stop in omit):
                continue
            bounds = (0, y, WIDTH, y+pitch)
            moving.append((old.crop(bounds), y, end))
            old.paste(DARK, bounds)
            new.paste(DARK, (0, end, WIDTH, end+pitch))
    return moving


def animate(lexer, size, names, before, step, color, bar):
    after = step["code"]
    old, top, pitch = layout(lexer, before, names, size, LEFT, 495)
    new, dest_top, _ = layout(lexer, after, names, size, LEFT, 495)
    for page in [old, new]:
        page.paste(bar.crop((0, 0, WIDTH, 104)))
    lift = step.get("lift")
    source = lift or step.get("highlight")
    start = list(boxes(before, source, top, pitch, size)) if source else []
    selected = highlight(old, start, color)
    focus = step.get("focus")
    targets = list(boxes(after, focus, dest_top, pitch, size)) if focus else []
    focused = highlight(new, targets, color)
    for i in range(1, 8):
        yield Image.blend(old, selected, ease(i/7)), 50
    yield selected, 650

    origin, destination = old.copy(), new.copy()
    if lift:
        ends = list(boxes(after, lift, dest_top, pitch, size))
        if len(ends) != 1:
            raise ValueError("Select one unambiguous lift destination.")
        target = ends[0]
        tile = selected.crop((start[0][0]-4, start[0][1], start[0][2]+4, start[0][3]))
        ImageDraw.Draw(tile).rounded_rectangle((0, 0, tile.width-1, tile.height-1), 6, outline=color, width=2)
        for area in start:
            origin.paste(DARK, area)
        destination.paste(DARK, target)
    moving = move_lines(origin, destination, before, after, pitch, top, dest_top, start if lift else [])
    frames = 30 if lift else 16
    blank = Image.new("RGB", origin.size, DARK)
    blank.paste(origin.crop((0, 0, WIDTH, 104)))
    for i in range(1, frames+1):
        t = i / frames
        travel = ease((t - .15) / .70)
        fade_time = .24 if lift else .5
        if t < .5:
            frame = Image.blend(origin, blank, ease(t / fade_time))
        else:
            frame = Image.blend(blank, destination, 1 - ease((1 - t) / fade_time))
        for strip, y, end in moving:
            frame.paste(strip, (0, mix(y, end, travel)))
        if lift:
            shade = .62 * 4 * travel * (1 - travel)
            frame.paste(Image.blend(frame.crop((0, 104, WIDTH, HEIGHT)),
                                    Image.new("RGB", (WIDTH, HEIGHT-104), DARK), shade), (0, 104))
            for x, y, _, _ in start:
                frame.paste(tile, (mix(x, target[0], travel)-4, mix(y, target[1], travel)))
        yield frame, 50
    for i in range(1, 8):
        yield Image.blend(frame, focused, ease(i/7)), 50
    yield focused, 1350
    for i in range(1, 8):
        yield Image.blend(focused, new, ease(i/7)), 50


def wrap(lines, columns):
    rows = []
    for line in lines:
        indent = len(line) - len(line.lstrip())
        rows.extend(textwrap.wrap(line, width=columns, subsequent_indent=" " * (indent+2),
                                  break_long_words=False, break_on_hyphens=False) or [""])
    return rows


def compare(scene, lexer, names, skill):
    frame = header(scene["file"], skill, LILAC)
    draw = ImageDraw.Draw(frame)
    draw.line((720, 140, 720, 851), "#323d53", 2)
    versions = [scene["before"], scene["steps"][-1]["code"]]
    for size in range(24, 16, -1):
        columns = int(650 / font(size).getlength("0"))
        pages = [wrap(lines, columns) for lines in versions]
        if size < 20:
            pages = [[line for line in page if line.strip()] for page in pages]
        if all(len(rows)*round(size*1.5) <= 654 and max(map(len, rows)) <= columns
               for rows in pages):
            break
    else:
        raise ValueError("Shorten the excerpt so both versions fit the comparison.")
    first, last = scene["steps"][0], scene["steps"][-1]
    selections = [first.get("highlight") or first.get("lift"), last.get("focus")]
    selections = scene.get("compare", selections)
    for i, rows in enumerate(pages):
        x = i * 720 + 40
        draw.text((x, 158), ["Before", "After"][i], [LILAC, GREEN][i], font(31, True), anchor="lm")
        code, top, pitch = layout(lexer, rows, names, size, x, 206 + len(rows)*round(size*1.5)/2)
        selection = selections[i]
        if selection and "\n" not in selection:
            marks = boxes(rows, selection, top, pitch, size, x, required=False)
            code = highlight(code, marks, [LILAC, GREEN][i])
        frame.paste(code.crop((x-5, 198, x+664, HEIGHT)), (x-5, 198))
    return frame


def fade(old, new):
    empty = Image.new("RGB", old.size, DARK)
    empty.paste(old.crop((0, 0, 278, 100)))
    for i in range(1, 6):
        yield Image.blend(old, empty, ease(i/5)), 50
    for i in range(1, 5):
        yield Image.blend(empty, new, ease(i/5)), 50


def walkthrough(story):
    skill = story["skill"]
    scenes = story.get("scenes", [story])
    if not scenes:
        raise ValueError("Provide at least one scene.")
    number = 0
    last = first = None
    comparisons = []
    for scene in scenes:
        filename = scene["file"]
        lexer = get_lexer_for_filename(filename, stripnl=False, ensurenl=False)
        before = scene["before"]
        states = [before] + [step["code"] for step in scene["steps"]]
        if len(states) < 2 or any(not lines or not isinstance(lines, list) for lines in states):
            raise ValueError("Provide before and at least one step as arrays of code lines.")
        size = min(30, int(495 / max(map(len, states))))
        longest = max(len(line) for rows in states for line in rows)
        while size >= 22 and font(size).getlength("0") * longest > WIDTH - 2*LEFT:
            size -= 1
        if size < 22:
            raise ValueError(f"Shorten or reflow {filename}. Aim for 17 lines of 70 columns.")
        names = {}
        page, _, _ = layout(lexer, before, names, size, LEFT, 495)
        page.paste(header(filename, "Without skill", LILAC).crop((0, 0, WIDTH, 104)))
        if last is None:
            first = page
        else:
            yield from fade(last, page)
        yield page, 2200
        for step in scene["steps"]:
            color = ACCENTS[number % len(ACCENTS)]
            number += 1
            if step.get("lift") and step.get("focus"):
                names[step["focus"]] = color
            bar = header(filename, f"{number:02}   {step['label']}", color)
            for last, duration in animate(lexer, size, names, before, step, color, bar):
                yield last, duration
            before = step["code"]
        last = last.copy()
        last.paste(header(filename, f"With {skill}", GREEN).crop((0, 0, WIDTH, 104)))
        yield last, 2300
        comparisons.append(compare(scene, lexer, names, skill))
    for comparison in comparisons:
        yield from fade(last, comparison)
        yield comparison, 6500
        last = comparison
    yield from fade(last, first)


def save(story, output):
    palette = Image.new("P", (1, 1))
    colors = [TEXT, GREY, BLUE, GREEN, GOLD, LILAC, PINK, "#9276e3", "#6345c5"]
    shades = [tint(color, i/27) for color in colors for i in range(28)]
    palette.putpalette([channel for shade in shades for channel in shade])
    frames, durations = [], []
    for image, ms in walkthrough(story):
        frame = image.quantize(palette=palette, dither=Image.Dither.NONE)
        frames.append(frame)
        durations.append(ms)
    frames[0].save(output, format="GIF", save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, disposal=1, optimize=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("story", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".gif":
        parser.error("Choose a .gif output file.")
    try:
        save(json.loads(args.story.read_text(encoding="utf-8")), args.output)
    except (ClassNotFound, KeyError, ValueError, OSError) as exc:
        parser.error(str(exc))
