# How much of a foothold can a second terrain map check?

On one ANYmal C traverse, a survey contradicted 13 of 190 tiles that looked level in the robot scans. It supported 104. The other 73 had too little survey coverage for a decision.

![Survey-registered tiles had 104 supported, 13 contradicted and 73 unresolved selections. Onboard placement gave 77, 49 and 68.](study/traverse-coverage.png)

The counts come from 30 scans and 340 candidate tiles per scan. A selection needed at least five occupied robot cells and a measured height range no greater than 0.10 m. With five survey cells required, 117 of the 190 selections were assessable. Asking for all nine survey cells left 13 assessable. These are scan–tile observations along a single traverse. [Per-scan counts](study/quadruped_footprints.csv)

How the scans were aligned also mattered. Using onboard motion and a single initial survey anchor gave 194 selections, of which the survey supported 77 and contradicted 49. It left 68 unresolved. [Onboard-placement counts](study/online_footprints.csv) · [Plot script](study/plot_traverse.py)

Run `python study/verify.py` to recompute the denominators from the released counts. Going back to the lidar scans requires the [ETH source files and registration instructions](study/README.md). The planning simulator in the repository root answers an earlier question.

Terrain mapping study by Vedant Thaker. [Edition history](study/PREPARATION.md) · [Technical-report catalog](https://github.com/VEDANT1602/research-library/blob/main/CATALOG.md)

[Paper (PDF)](manuscript.pdf) · [Editable text](manuscript.md) · [Methods and study files](study/README.md) · [Manuscript history](study/VERSION.md)

[Author-owned software license](LICENSE) · [Third-party terms](LICENSING.md) · [Previous version](https://github.com/VEDANT1602/foothold-margin-planning/tree/2e7d668bf2e9a99f13f74f270c2f11029a3a180a)
