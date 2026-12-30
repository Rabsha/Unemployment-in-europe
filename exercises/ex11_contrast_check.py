"""Exercise 11: contrast and colour-blindness check for the project charts.

Run from the project folder:  python exercises/ex11_contrast_check.py
Contrast formula: WCAG 2.x. Colour-blindness: simulation matrices of
Machado, Oliveira and Fernandes (2009), full severity, applied to linear RGB.
"""

WHITE = "#ffffff"

# (chart, part of the chart, colour before the check, colour after the fix, WCAG reference)
PARTS = [
    ("all", "Title, country names and value labels (text)", "#191919", "#191919", 4.5),
    ("all", "Subtitle, axis text and source (text)", "#666666", "#666666", 4.5),
    ("1, 3", "EU-27 / overall (blue)", "#257de0", "#257de0", 3),
    ("1", "Greece, Spain, Czechia (dark lines)", "#666666", "#191919", 3),
    ("1", "Other countries (thin grey lines)", "#d4d4d4", "#8c8c8c", 3),
    ("2", "Men (green)", "#00b894", "#00806a", 3),
    ("2", "Women (violet)", "#6a4ce2", "#6a4ce2", 3),
    ("3", "Youth (orange)", "#f47230", "#c2500f", 3),
    ("2, 3", "Line between two points", "#c2c2c2", "#8c8c8c", 3),
    ("4", "Rate fell (blue bars)", "#257de0", "#257de0", 3),
    ("4", "Rate rose (red bars)", "#ec4647", "#ec4647", 3),
    ("all", "Gridlines (decorative)", "#e7e7e7", "#e7e7e7", None),
]

# Colours that must be told apart in the same chart
PAIRS = [("2: men / women", "#00806a", "#6a4ce2"),
         ("3: youth / overall", "#c2500f", "#257de0"),
         ("4: fell / rose", "#257de0", "#ec4647")]

SIMULATION = {
    "Protanopia": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
    "Deuteranopia": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
    "Tritanopia": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]],
}


def linear(colour):
    """Hex colour -> linear red, green and blue (0-1)."""
    channels = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]


def contrast(colour_1, colour_2):
    """WCAG contrast ratio between two hex colours."""
    light = [0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b in (linear(colour_1), linear(colour_2))]
    return (max(light) + 0.05) / (min(light) + 0.05)


def simulate(colour, matrix):
    """The hex colour as seen with a type of colour-blindness."""
    rgb = linear(colour)
    result = "#"
    for row in matrix:
        c = min(max(sum(m * v for m, v in zip(row, rgb)), 0), 1)
        c = c * 12.92 if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
        result += f"{round(c * 255):02x}"
    return result


if __name__ == "__main__":
    print("CONTRAST ON WHITE")
    for chart, part, before, after, minimum in PARTS:
        old, new = contrast(before, WHITE), contrast(after, WHITE)
        result = "decorative" if minimum is None else "passes" if new >= minimum else "DOES NOT PASS"
        print(f"chart {chart:5}| {part:46}| {before} {old:5.2f} -> {after} {new:5.2f} | min {minimum} | {result}")

    print("\nCOLOUR-BLINDNESS SIMULATION")
    for name, first, second in PAIRS:
        for kind, matrix in SIMULATION.items():
            a, b = simulate(first, matrix), simulate(second, matrix)
            print(f"{name:20}| {kind:13}| {a} on white {contrast(a, WHITE):.2f} | {b} on white {contrast(b, WHITE):.2f}")
