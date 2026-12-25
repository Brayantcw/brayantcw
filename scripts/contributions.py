"""Draw the last year of GitHub contributions as SVG (light and dark).

Usage: contributions.py calendar.json output_dir
"""
import json
import pathlib
import sys
from datetime import date

LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
THEMES = {
    "light": ("#59636e", ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"]),
    "dark": ("#9198a1", ["#21262d", "#0e4429", "#006d32", "#26a641", "#39d353"]),
}
STEP, CELL, LEFT, TOP = 15, 12, 34, 48


def draw(calendar, text, colors):
    weeks = calendar["weeks"]
    width, height = LEFT + len(weeks) * STEP, TOP + 7 * STEP
    title = f"{calendar['totalContributions']:,} contributions in the last year"
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{title}">',
        f'<g fill="{text}" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif" font-size="11">',
        f'<text x="{LEFT}" y="15" font-size="15" font-weight="600">{title}</text>',
    ]
    last_label = -3
    previous = None
    for i, week in enumerate(weeks):
        month = date.fromisoformat(week["contributionDays"][0]["date"]).strftime("%b")
        if month != previous and i - last_label >= 3 and i < len(weeks) - 2:
            out.append(f'<text x="{LEFT + i * STEP}" y="{TOP - 7}">{month}</text>')
            last_label = i
        previous = month
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text x="0" y="{TOP + row * STEP + 10}">{name}</text>')
    out.append("</g>")
    for i, week in enumerate(weeks):
        for day in week["contributionDays"]:
            color = colors[LEVELS.index(day["contributionLevel"])]
            out.append(
                f'<rect x="{LEFT + i * STEP}" y="{TOP + day["weekday"] * STEP}" '
                f'width="{CELL}" height="{CELL}" rx="2" fill="{color}"/>'
            )
    return "\n".join(out + ["</svg>\n"])


def main():
    data = json.loads(pathlib.Path(sys.argv[1]).read_text())
    calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    target = pathlib.Path(sys.argv[2])
    target.mkdir(parents=True, exist_ok=True)
    for name, (text, colors) in THEMES.items():
        (target / f"contributions-{name}.svg").write_text(draw(calendar, text, colors))


if __name__ == "__main__":
    main()
