"""Build the tables and the file-by-request raster from the Git replay."""

import csv
from collections import Counter
from pathlib import Path

from .replay import OUT, REVISIONS, write_table


def rows(name):
    with (OUT / name).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def summarize():
    changes = rows("changes.csv")
    trials = rows("omissions.csv")
    assert len(changes) == len(trials)
    assert all(int(r["wrong_outputs"]) or r["import_error"] == "True" for r in trials)
    totals = []
    for case in list(REVISIONS)[1:]:
        for design in "abc":
            cells = [r for r in changes if (r["case"], r["design"]) == (case, design)]
            omitted = [r for r in trials if (r["case"], r["design"]) == (case, design)]
            totals.append(
                dict(
                    case=case,
                    design=design,
                    files=len(cells),
                    added=sum(int(r["added"]) for r in cells),
                    removed=sum(int(r["removed"]) for r in cells),
                    omissions_with_price_disagreement=sum(
                        int(r["split_prices"]) > 0 for r in omitted
                    ),
                )
            )
    write_table("summary.csv", totals)
    for design in "abc":
        selected = [r for r in totals if r["design"] == design]
        print(
            design,
            sum(r["files"] for r in selected),
            "file touches,",
            sum(r["omissions_with_price_disagreement"] for r in selected),
            "split-price trials",
        )
    return changes


def chart(changes):
    from matplotlib.figure import Figure
    from matplotlib.patches import FancyBboxPatch

    fig = Figure(figsize=(6, 5.3), facecolor="#101923")
    ax = fig.subplots()
    fig.subplots_adjust(left=0.025, right=0.975, top=0.98, bottom=0.02)
    ax.set(xlim=(0, 10), ylim=(10.95, -1.7))
    ax.set_axis_off()
    ink = "#e4ecf8"
    x0 = 4.4
    cases = list(REVISIONS)[1:]
    for i, case in enumerate(cases):
        ax.text(x0 + i, -1, case, ha="center", va="center", fontsize=13, color=ink)
    y = 0
    for design, color in zip("abc", ["#f2b48a", "#bdadff", "#8fe3ca"], strict=True):
        counts = Counter(r["path"] for r in changes if r["design"] == design)
        for path in sorted(counts):
            label = Path(path).stem.replace("__init__", "dispatch")
            ax.text(
                0.18, y, design.upper(), color=color, fontsize=15, weight="bold", va="center"
            )
            ax.text(0.8, y, label, color=ink, fontsize=15, va="center")
            for i, case in enumerate(cases):
                active = any(r["case"] == case and r["path"] == path for r in changes)
                ax.add_patch(
                    FancyBboxPatch(
                        (x0 + i - 0.4, y - 0.36),
                        0.8,
                        0.72,
                        boxstyle="round,pad=0.01,rounding_size=0.09",
                        linewidth=0,
                        facecolor=color if active else "#263644",
                    )
                )
                if active:
                    ax.text(
                        x0 + i, y, "×", ha="center", va="center", fontsize=17, color="#101923"
                    )
            y += 1
        y += 0.6
    fig.savefig(OUT / "touches.png", dpi=180)


if __name__ == "__main__":
    chart(summarize())
