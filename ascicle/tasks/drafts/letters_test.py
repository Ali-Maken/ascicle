import sys, zlib
from pathlib import Path
from ascicle.picture import picture
from ascicle.picture.colours import pick_by_light, pick_colour, red_green_blue
TINT = (0.015, 0.018, 0.04)
SMOOTH = ".:-=+*#%@"
ROUGH = {
    (189, 231): ["%8&", "#8%", "W#M", "@MW", "@M#", "@@M"],
    (103,): ["=+*", "xvn", "nzx", "#%n", "%#&"],
    (60,): [";:,", "/;:", "\\/x", "x%/", "%#\\", "#%&"],
    (17, 60): [".,:", ":;,", ";:/", "/x;", "x%/"],
    (24, 67, 110): [".:o", "o:c", "oec", "o0e", "O08", "08O"],
    (23,): ["|!^", "^|/", "^A|"],
}
WATER = {(24,): ["  -", " -~", "~-~", "~=~", "=~="]}
WALLS = {(17,), (52,), (53,), (24,), (60,), (234,), (23,)}
is_city = "city" in " ".join(sys.argv)
def light_of(p): return max(0, min(1, p.light)) if p and p.colours else 0
def kind(p):
    if not p or not p.colours: return None
    if is_city: return p.colours if p.colours in WALLS else None
    return p.colours if p.colours in ROUGH else None
def scale(c, s): return tuple(min(1, x * s) for x in c)
def find_cell(cells, row, column):
    p = cells.get((row, column, "middle")) or cells.get((row, column, "top")) or cells.get((row, column, "bottom"))
    if not p or not p.colours: return " ", None, TINT
    if p.character: return p.character, pick_colour(p.colours, 1), TINT
    light = sum(light_of(cells.get((row, column, part))) for part in ("top", "middle", "bottom")) / 3
    if light < 0.04: return " ", None, TINT
    base = red_green_blue(pick_colour(p.colours, round(p.light, 2)))
    noise = zlib.crc32(f"{row},{column}".encode())
    mine = kind(p)
    if mine is None or (is_city and row > 27):
        if not is_city and p.colours in WATER:
            letters = WATER[p.colours][min(4, int(light * 5))]
            return letters[noise % 3], scale(base, 0.25 + light), TINT
        is_sky = isinstance(p.colours[0], tuple) and light < 0.62
        ramp = ".:-=+" if is_sky else SMOOTH
        return pick_by_light(ramp, light), scale(base, 0.25 + light), TINT
    def differs(dx, dy):
        q = cells.get((row + dy, column + dx, "middle"))
        return not (q and q.character) and (kind(q) != mine)
    l, r, u, d = differs(-1, 0), differs(1, 0), differs(0, -1), differs(0, 1)
    if is_city: edge = "_" if u else "|" if l or r else None
    else: edge = "/" if (u and l) or (d and r) else "\\" if (u and r) or (d and l) else "(" if l else ")" if r else "_" if u else None
    if edge: return edge, scale(base, 0.45 + light), TINT
    if is_city: return "#" if (row + column) % 2 else "%", scale(base, 0.3 + light), TINT
    letters = ROUGH[mine][min(len(ROUGH[mine]) - 1, int(light * len(ROUGH[mine])))]
    return letters[noise % len(letters)], scale(base, (0.2 + light) * (0.85 + 0.3 * (noise // 7 % 100) / 100)), TINT
picture.find_cell = find_cell
exec(compile(Path("tests/take_picture.py").read_text(), "take_picture", "exec"), {"__name__": "__main__"})
