"""Plot what the survey measured at selected tiles on the ANYmal traverse."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt


root = Path(__file__).resolve().parent
labels = ("Survey-registered", "Onboard placement")
categories = ("supported", "contradicted", "unresolved")
totals = []
for filename in ("quadruped_footprints.csv", "online_footprints.csv"):
    with (root / filename).open(newline="") as stream:
        scans = [r for r in csv.DictReader(stream) if r["required_robot"] == r["required_survey"] == "5"]
    assert len({r["scan"] for r in scans}) == len(scans) == 30
    values = [sum(int(row[k]) for row in scans) for k in categories]
    assert sum(values) == sum(int(row["selected"]) for row in scans)
    totals.append(values)

fig, ax = plt.subplots(figsize=(7, 2.45), constrained_layout=True)
left = [0, 0]
for i, (category, color) in enumerate(zip(categories, ("#166153", "#a44329", "#d4d4cd"))):
    widths = [values[i] for values in totals]
    ax.barh(labels, widths, left=left, color=color, label=category.capitalize(), height=.49)
    for y, (start, width) in enumerate(zip(left, widths)):
        ax.text(start + width/2, y, str(width), ha="center", va="center",
                color="white" if i < 2 else "#242424")
    left = [start + width for start, width in zip(left, widths)]
ax.invert_yaxis()
ax.set_xlim(0, 200)
ax.set_xlabel("Selected scan–tile observations")
ax.spines[["top", "right", "left"]].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.legend(loc="lower center", bbox_to_anchor=(.5, 1), ncol=3, frameon=False)
fig.savefig(root / "traverse-coverage.png", dpi=160, metadata={"Software": None})
