"""Plot fictional before-and-after readings from six independent specimens."""

from statistics import mean, stdev

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def main():
    pairs = [(4.2, 5.1), (4.8, 5.6), (5.3, 5.0), (5.9, 6.9), (6.4, 7.2), (7.0, 7.4)]
    changes = [after - before for before, after in pairs]

    figure, (paired, change) = plt.subplots(1, 2, figsize=(6.8, 3.0), layout="constrained")
    for before, after in pairs:
        paired.plot([0, 1], [before, after], "o-", color="#365977")
    paired.set(
        xlim=(-0.25, 1.25),
        xticks=[0, 1],
        xticklabels=["Before", "After"],
        ylabel="Signal (a.u.)",
        title=f"Paired readings (n = {len(pairs)})",
    )

    change.axhline(0, color="#595959", linewidth=1, linestyle=":")
    change.scatter([0] * len(changes), changes, color="#365977")
    change.errorbar(
        1,
        mean(changes),
        yerr=stdev(changes),
        fmt="D",
        color="#8B3D20",
        capsize=4,
    )
    change.set(
        xlim=(-0.35, 1.35),
        xticks=[0, 1],
        xticklabels=["Individual", "Mean ± SD"],
        ylabel="After − before (a.u.)",
        title="Within-specimen change",
    )
    figure.savefig("paired_measurements.pdf")
    plt.close(figure)


if __name__ == "__main__":
    main()
