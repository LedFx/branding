"""Draws the LedFx logo: every SVG in svg/.

The numbers here are the logo. Change them here and run build.py; a change made
in an SVG itself is lost at the next build.

All drawings use a box of 512. Angles go clockwise from the top.
"""

from collections.abc import Callable
from dataclasses import dataclass
from math import cos, degrees, hypot, radians, sin

from proposed_names import NAMES

DARK = "#2c2f33"
WHITE = "#ffffff"
BLACK = "#000000"
PLATE = "#1b1d20"
CENTER = 256

# "LedFx" as outlines, from Geist Bold 1.800 (SIL Open Font License 1.1), the
# typeface of LedFx's own pages. It starts at 0 on the baseline; the capitals
# are 203 high, as high as the FX in the round logo.
NAME = (
    "M0 0V-203H43.5V-11.6L19.3 -36.5H137.1V0Z"
    "M226.8 3.4Q203.3 3.4 186 -6.5Q168.6 -16.4 159 -34.4Q149.5 -52.4 149.5 -76.6Q149.5 -100.8 "
    "159 -118.7Q168.6 -136.6 185.8 -146.6Q203.1 -156.7 226.4 -156.7Q249.2 -156.7 266.2 "
    "-146.7Q283.1 -136.7 292.3 -118.1Q301.5 -99.6 301.5 -73.8V-65.1H193.8Q194.8 -46.9 203.8 "
    "-38Q212.8 -29 227.5 -29Q238.5 -29 245.8 -33.7Q253.1 -38.4 256.2 -47.8L299.4 -45.3Q293.2 "
    "-22.2 273.8 -9.4Q254.5 3.4 226.8 3.4ZM193.8 -91.4H257.7Q256.9 -108.2 248.3 -116.6Q239.8 "
    "-124.9 226.4 -124.9Q213.1 -124.9 204.3 -116.1Q195.6 -107.4 193.8 -91.4Z"
    "M382.4 3.4Q363.1 3.4 349 -6.4Q334.9 -16.2 327.2 -34.2Q319.6 -52.2 319.6 -76.6Q319.6 "
    "-101.1 327.3 -119.1Q335 -137.1 349.2 -146.9Q363.4 -156.7 382.4 -156.7Q398.8 -156.7 410.7 "
    "-150Q422.6 -143.3 428.7 -131.4V-203H471.6V0H430.5L429.6 -22.5Q423.3 -10.2 410.9 "
    "-3.4Q398.5 3.4 382.4 3.4ZM396.6 -29.6Q406.9 -29.6 414.1 -34.9Q421.2 -40.2 425 "
    "-50.7Q428.7 -61.2 428.7 -76.6Q428.7 -92.3 425 -102.7Q421.2 -113.2 414.1 -118.4Q406.9 "
    "-123.7 396.6 -123.7Q381.5 -123.7 372.7 -111.1Q363.8 -98.5 363.8 -76.6Q363.8 -55.2 372.7 "
    "-42.4Q381.7 -29.6 396.6 -29.6Z"
    "M507.5 0V-203H647.5V-166.5H526.8L551 -191.4V-98.4L526.8 -117.3H642.4V-81.1H526.8L551 "
    "-100.1V0Z"
    "M659.5 0 714.1 -77.8 661 -153.3H706.6L739.3 -104L771.2 -153.3H817.6L764.8 -77.5L819.1 "
    "0H773.6L739.9 -51.9L706 0Z"
)
NAME_WIDTH = 819


# The rainbow -----------------------------------------------------------------


@dataclass(frozen=True)
class Rainbow:
    """A rainbow around the center. Its hue also moves with the radius, so the colors lean.

    Measured from the original PNGs; see the README.
    """

    turn: int  # 1: the hue grows clockwise, -1: counter-clockwise
    hue: float  # the hue at the center, straight up
    lean: float  # degrees of hue for each unit of radius
    low: int  # the darkest and the lightest a channel gets
    high: int
    sectors: int

    def color(self, hue: float) -> str:
        def channel(shift: int) -> int:
            distance = abs((hue - shift + 180) % 360 - 180)
            share = min(1.0, max(0.0, 2 - distance / 60))
            return round(self.low + (self.high - self.low) * share)

        return f"#{channel(0):02x}{channel(120):02x}{channel(240):02x}"

    def at(self, angle: float, radius: float) -> str:
        return self.color(self.hue + self.turn * angle + self.lean * radius)


RIM = Rainbow(turn=-1, hue=270, lean=360 / 256, low=0x47, high=0xFF, sectors=48)
# The square has the same colors at the same angles as the rim, but there is more
# room outside the disc, so its rainbow leans less.
SQUARE = Rainbow(turn=-1, hue=134, lean=0.486, low=0x47, high=0xFF, sectors=72)


def rainbow(colors: Rainbow, inner: float, outer: Callable[[float], float]) -> str:
    """Sectors from the center to beyond the outer edge. The caller clips them.

    SVG has no conic gradient. A sector is so narrow that a straight gradient
    has the same colors, and all share one list of stops. Each reaches
    under the next, so that no background shows through where two meet.
    """
    step = 360 / colors.sectors
    stops = "".join(
        f'<stop offset="{n / 6:.4g}" stop-color="{colors.color(n * 60)}"/>' for n in range(7)
    )
    gradients = [f'<linearGradient id="hues">{stops}</linearGradient>']
    sectors = []
    for n in range(colors.sectors):
        angle = n * step
        middle = (inner + outer(angle)) / 2
        across = (cos(radians(angle)), sin(radians(angle)))
        out = (across[1], -across[0])
        around = colors.turn * degrees(1 / middle)
        slope = [around * a + colors.lean * o for a, o in zip(across, out, strict=True)]
        steepness = hypot(*slope) ** 2
        hue = (colors.hue + colors.turn * angle + colors.lean * middle) % 360
        start = [CENTER + middle * o - hue * s / steepness for o, s in zip(out, slope, strict=True)]
        end = [a + 360 * s / steepness for a, s in zip(start, slope, strict=True)]
        gradients.append(
            f'<linearGradient id="h{n}" xlink:href="#hues" gradientUnits="userSpaceOnUse"'
            f' spreadMethod="repeat" x1="{start[0]:.1f}" y1="{start[1]:.1f}"'
            f' x2="{end[0]:.1f}" y2="{end[1]:.1f}"/>'
        )
        # The last sector must not cover the first, so the first comes once more on top.
        for back, front in [(n, 1.5), (0, 0.5)][: 2 if n == colors.sectors - 1 else 1]:
            corners = []
            for a in ((back - 0.5) * step, (back + front) * step):
                reach = outer(a) * 1.2
                corners.append(
                    f"{CENTER + reach * sin(radians(a)):.1f} {CENTER - reach * cos(radians(a)):.1f}"
                )
            sectors.append(
                f'<path fill="url(#h{back})" d="M{CENTER} {CENTER}L{corners[0]}L{corners[1]}Z"/>'
            )
    return f"<defs>{''.join(gradients)}</defs>\n" + "\n".join(sectors)


# The FX ----------------------------------------------------------------------


def number(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


def path(*shapes: list[tuple[float, float]]) -> str:
    return "".join(
        "M" + "L".join(f"{number(x)} {number(y)}" for x, y in shape) + "Z" for shape in shapes
    )


@dataclass(frozen=True)
class Fx:
    """The FX, by its five horizontal lines and its width around a middle."""

    top: float = 154.5
    bar: float = 195.5  # where the F's upper bar ends
    arm: float = 215  # where its lower bar starts
    middle: float = 256
    bottom: float = 357.5
    width: float = 363
    center: float = CENTER
    stroke: float = 61  # of a slanted stroke, for a width of 363
    gap: float = 29.5  # between the F's lower bar and the X, for a width of 363

    def path(self) -> str:
        scale = self.width / 363
        stroke = self.stroke * scale
        slant = (106 * scale - stroke / 2) / (self.middle - self.top)
        left = self.center - self.width / 2
        x = self.center + 75.5 * scale  # the X's middle
        waist = x - stroke / 2

        def along(start: float, line: float) -> float:
            """How far a stroke has moved sideways from the middle line."""
            return start + slant * abs(self.middle - line)

        inside = 106 * scale - stroke
        notch = inside / slant
        bar_left = left + 9.5 * scale
        arm_left = left + 54.5 * scale
        arm_right = waist - self.gap * scale
        foot = slant * (self.bottom - self.middle)
        # Where the leg's left edge meets the slanted end of the lower bar.
        elbow = (self.bottom + self.arm - (arm_left - left) / slant) / 2
        return path(
            [
                (bar_left, self.top),
                (x - inside, self.top),
                (x, self.top + notch),
                (x + inside, self.top),
                (x + inside + stroke, self.top),
                (x + stroke / 2, self.middle),
                (x + stroke / 2 + foot, self.bottom),
                (x - stroke / 2 + foot, self.bottom),
                (x, self.middle + stroke / 2 / slant),
                (x + stroke / 2 - foot, self.bottom),
                (waist - foot, self.bottom),
                (waist, self.middle),
                (waist - slant * (self.middle - self.bar), self.bar),
                (bar_left + slant * (self.bar - self.top), self.bar),
            ],
            [
                (left, self.bottom),
                (left + stroke, self.bottom),
                (left + stroke + foot, self.middle),
                (arm_right, self.middle),
                (arm_right - slant * (self.middle - self.arm), self.arm),
                (arm_left, self.arm),
                (arm_left + slant * (elbow - self.arm), elbow),
            ],
        )


# The pictures ----------------------------------------------------------------


@dataclass(frozen=True)
class Drawing:
    body: str
    width: int = 512
    height: int = 512

    def svg(self, width: int | None = None, height: int | None = None) -> str:
        """The whole file, on request in the middle of a box of another shape."""
        width, height = width or self.width, height or self.height
        scale = max(self.width / width, self.height / height)
        box = (width * scale, height * scale)
        corner = ((self.width - box[0]) / 2, (self.height - box[1]) / 2)
        view = " ".join(number(value) for value in (*corner, *box))
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
            f' width="{width}" height="{height}" viewBox="{view}">\n'
            f"<title>LedFx</title>\n{self.body}\n</svg>\n"
        )


def circle(radius: float, fill: str) -> str:
    return f'<circle cx="{CENTER}" cy="{CENTER}" r="{number(radius)}" fill="{fill}"/>'


def letters(fx: Fx, fill: str = WHITE) -> str:
    return f'<path fill="{fill}" d="{fx.path()}"/>'


def rim(inner: float, *, hollow: bool = False) -> str:
    """The rainbow from the inner radius to the edge of the box."""
    edge = "M256 0A256 256 0 0 1 256 512A256 256 0 0 1 256 0Z"
    if hollow:
        r, top, bottom = number(inner), number(CENTER - inner), number(CENTER + inner)
        edge += f"M256 {top}A{r} {r} 0 0 0 256 {bottom}A{r} {r} 0 0 0 256 {top}Z"
    return (
        f'<clipPath id="rim"><path d="{edge}"/></clipPath>\n'
        f'<g clip-path="url(#rim)">\n{rainbow(RIM, inner, lambda _: 256)}\n</g>'
    )


def icon(inner: float = 231, fx: Fx | None = None) -> str:
    """The round logo: a rainbow rim, a dark disc, a white FX."""
    return f"{rim(inner)}\n{circle(inner, DARK)}\n{letters(fx or Fx())}"


def small_icon(size: int, lines: tuple[float, ...], width: float, edge: float) -> str:
    """The round logo for one small size, given in that size's pixels.

    The FX is larger, the rim thinner, and the FX's horizontal lines lie between
    two pixels, so that they stay sharp.
    """
    pixel = 512 / size
    fx = Fx(*(line * pixel for line in lines), width=width * pixel)
    return icon(CENTER - edge * pixel, fx)


def square(inner: float = 227, scale: float = 1) -> str:
    """The rainbow to all four edges, for places that cut out their own shape."""

    def edge(angle: float) -> float:
        return CENTER / max(abs(sin(radians(angle))), abs(cos(radians(angle))))

    classic = Fx()
    lines = (classic.top, classic.bar, classic.arm, classic.middle, classic.bottom)
    fx = Fx(*(CENTER + (line - CENTER) * scale for line in lines), width=363 * scale)
    return f"{rainbow(SQUARE, inner, edge)}\n{circle(inner, DARK)}\n{letters(fx)}"


def mark(fill: str) -> str:
    """The FX alone, 508 wide in a box of 512 by 320."""
    scale = 508 / 363
    lines = (160 + (line - CENTER) * scale for line in (154.5, 195.5, 215, 256, 357.5))
    return letters(Fx(*lines, width=508), fill)


# The free space round the wide logo, and between the icon and the name.
MARGIN = 48
GAP = 90


def wide(
    color: str, name: str = NAME, width: int = NAME_WIDTH, capitals: int = 203, gap: int = GAP
) -> Drawing:
    """The round logo with the name beside it."""
    baseline = number(CENTER + capitals / 2)
    text = f'<path fill="{color}" transform="translate({512 + gap} {baseline})" d="{name}"/>'
    return Drawing(
        placed(f"{icon()}\n{text}", MARGIN, MARGIN, 1),
        512 + gap + width + 2 * MARGIN,
        512 + 2 * MARGIN,
    )


def placed(body: str, x: float, y: float, scale: float) -> str:
    return f'<g transform="translate({number(x)} {number(y)}) scale({scale:.4g})">\n{body}\n</g>'


def plate(width: int, height: int, logo: float, corner: int) -> Drawing:
    """The wide logo on a dark plate of its own, for places with only one picture."""
    name = wide(WHITE)
    scale = logo / name.width
    left, top = (width - logo) / 2, (height - name.height * scale) / 2
    return Drawing(
        f'<rect width="{width}" height="{height}" rx="{corner}" fill="{PLATE}"/>\n'
        + placed(name.body, left, top, scale),
        width,
        height,
    )


SHIELD = "M425 336C397 354 370 361 342 361V425C342 463 372 490 425 508C478 490 508 463 508 425V361C480 361 453 354 425 336Z"
# A few pixels show no curves: a flat top makes it a shield.
SMALL_SHIELD = "M342 342H508V424C508 466 470 492 425 508C380 492 342 466 342 424Z"


def shield(*, small: bool = False) -> str:
    """The installer's badge: Windows asks for administrator rights."""
    shape = SMALL_SHIELD if small else SHIELD
    quarters = (
        (341, 335, "#1fa2e6"),
        (425, 335, "#ffd500"),
        (341, 425, "#ffc400"),
        (425, 425, "#0c88da"),
    )
    return (
        f'<clipPath id="shield"><path d="{shape}"/></clipPath>\n<g clip-path="url(#shield)">'
        + "".join(f'<path fill="{fill}" d="M{x} {y}h84v90h-84z"/>' for x, y, fill in quarters)
        + "</g>"
    )


def cross(arm: float = 22, thickness: float = 13, ends: str = "round") -> str:
    """The uninstaller's badge."""
    return (
        '<linearGradient id="cross" x2="0" y2="1"><stop stop-color="#ea6420"/>'
        '<stop offset="1" stop-color="#cf3f0b"/></linearGradient>\n'
        '<circle cx="424" cy="431" r="73" fill="url(#cross)"/>'
        f'<path stroke="#fff" stroke-width="{number(thickness)}" stroke-linecap="{ends}"'
        f' d="M{number(424 - arm)} {number(431 - arm)}l{number(2 * arm)} {number(2 * arm)}'
        f'm0 {number(-2 * arm)}l{number(-2 * arm)} {number(2 * arm)}"/>'
    )


# Half the width of the badge in the small sizes, in pixels.
BADGE = {16: 4, 20: 5, 24: 6, 32: 6, 40: 8, 48: 8}


def small_badge(name: str, size: int) -> str:
    """A badge for a small size: larger, and with its middle between two pixels."""
    half = BADGE[size]
    middle = 512 * (1 - half / size)
    if name == "install":
        scale = 512 * half / size / (508 - 425)
        return placed(shield(small=True), *([middle - 425 * scale] * 2), scale)
    scale = 512 * half / size / 73
    pixel = 73 / half
    badge = cross(round(half / 2) * pixel, (1 if half < 8 else 1.5) * pixel, "butt")
    return placed(badge, middle - 424 * scale, middle - 431 * scale, scale)


# The sizes that have a drawing of their own: the FX's lines, its width, the rim.
SMALL = {
    16: ((4, 6, 7, 8, 12), 12, 1),
    20: ((5, 7, 8, 10, 15), 15, 1),
    24: ((6, 8, 9, 12, 18), 18.4, 1),
    32: ((9, 12, 13, 16, 23), 25, 1.25),
    40: ((11, 15, 16.5, 20, 29), 29, 1.75),
    48: ((14, 18, 20, 24, 34), 35.5, 2.2),
}
BADGES = {"install": shield, "uninstall": cross}


def drawings() -> dict[str, Drawing]:
    """Every still picture, by its name in svg/."""
    small = {size: small_icon(size, *how) for size, how in SMALL.items()}
    pictures = {
        "icon": Drawing(icon()),
        "icon-bold": Drawing(small[32]),
        "square": Drawing(square()),
        "maskable": Drawing(square(inner=215, scale=0.9)),
        "ring": Drawing(rim(231, hollow=True)),
        "fx-white": Drawing(mark(WHITE), 512, 320),
        "fx-black": Drawing(mark(BLACK), 512, 320),
    }
    for size, body in small.items():
        pictures[f"small/icon-{size}"] = Drawing(body)
    for name, badge in BADGES.items():
        pictures[name] = Drawing(f"{icon()}\n{badge()}")
        for size, body in small.items():
            corner = small_badge(name, size)
            pictures[f"small/{name}-{size}"] = Drawing(f"{body}\n{corner}")
    return pictures


def proposals() -> dict[str, Drawing]:
    """Not chosen yet, by name in proposals/."""
    return {
        "wide-a-on-light": wide(DARK),
        "wide-a-on-dark": wide(WHITE),
        "banner": plate(1320, 512, 1160, 64),
        "social": plate(1280, 640, 960, 0),
        **{f"wide-{letter}-on-light": wide(DARK, *name) for letter, name in NAMES.items()},
        **{f"wide-{letter}-on-dark": wide(WHITE, *name) for letter, name in NAMES.items()},
    }


# The animation ---------------------------------------------------------------

# As in the original, which has 121 pictures at 30 a second: the rim makes four
# turns to the left, while strokes write the FX.
FRAMES = 121
SECONDS = FRAMES / 30


@dataclass(frozen=True)
class Stroke:
    """A line that uncovers a part of the FX while it is drawn."""

    line: str
    length: float
    start: int  # frames
    end: int


BAR_AND_X = (
    Stroke("M70 175H271.3L340 267.4", 317, 25, 70),
    Stroke("M240.8 377.6L340 246.6", 165, 49, 70),
    Stroke("M331.5 256L421.2 135.7", 151, 72, 87),
    Stroke("M331.5 256L421.2 376.3", 151, 72, 87),
)
LEG_AND_ARM = (
    Stroke("M89.8 377.6L192.5 240", 172, 25, 48),
    Stroke("M120 235.5H280", 160, 50, 72),
)
# The turns: (from frame, to frame, from degrees, to degrees, curve). A curve is
# the two middle heights of a CSS cubic-bezier at 1/3 and 2/3 of the time.
TURNS = ((0, 52, 0, -1000, (0, 0.783)), (52, 120, -1000, -1440, (0.667, 1)))


def animation(frame: int | None = None) -> str:
    """One picture of the animation, or without a frame all of it, moved by CSS."""
    first, second = path_parts(Fx().path())
    masks, rules = [], []
    for name, strokes in (("x", BAR_AND_X), ("f", LEG_AND_ARM)):
        lines = []
        for n, stroke in enumerate(strokes):
            hidden = 0.0
            if frame is None:
                rules.append(
                    f"@keyframes {name}{n}{{0%,{percent(stroke.start)}"
                    f"{{stroke-dashoffset:{stroke.length}}}{percent(stroke.end)},to{{stroke-dashoffset:0}}}}"
                    f"#{name}{n}{{animation-name:{name}{n}}}"
                )
            else:
                done = (frame - stroke.start) / (stroke.end - stroke.start)
                hidden = stroke.length * (1 - min(1.0, max(0.0, done)))
            lines.append(
                f'<path id="{name}{n}" d="{stroke.line}" stroke-dasharray="{stroke.length}'
                f' {stroke.length + 9}" stroke-dashoffset="{number(hidden)}"/>'
            )
        masks.append(
            f'<mask id="{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
            f'<g fill="none" stroke="#fff" stroke-width="62">{"".join(lines)}</g></mask>'
        )
    turn = 0.0
    if frame is None:
        steps = [
            f"{percent(start)}{{transform:rotate({a}deg);"
            f"animation-timing-function:cubic-bezier(.333,{one},.667,{two})}}"
            for start, _, a, _, (one, two) in TURNS
        ]
        last = TURNS[-1]
        steps.append(f"{percent(last[1])},to{{transform:rotate({last[3]}deg)}}")
        rules.append(f"@keyframes turn{{{''.join(steps)}}}#turn{{animation-name:turn}}")
    else:
        for start, end, a, b, (one, two) in TURNS:
            if start <= frame <= end:
                t = (frame - start) / (end - start)
                turn = a + (b - a) * (3 * (1 - t) ** 2 * t * one + 3 * (1 - t) * t**2 * two + t**3)
    style = (
        f"<style>#turn,mask path{{animation:{SECONDS:.4g}s linear infinite}}"
        f"#turn{{transform-origin:256px 256px}}{''.join(rules)}"
        "@media(prefers-reduced-motion:reduce){#turn,mask path{animation:none}}</style>\n"
        if frame is None
        else ""
    )
    return (
        f'{style}{"".join(masks)}\n<g id="turn" transform="rotate({number(turn)} 256 256)">\n'
        f"{rim(231)}\n</g>\n{circle(231, DARK)}\n"
        f'<g fill="{WHITE}"><path mask="url(#x)" d="{first}"/><path mask="url(#f)" d="{second}"/></g>'
    )


def percent(frame: int) -> str:
    return f"{number(100 * frame / FRAMES)}%"


def path_parts(shapes: str) -> tuple[str, str]:
    first, second = shapes.split("Z")[:2]
    return first + "Z", second + "Z"
