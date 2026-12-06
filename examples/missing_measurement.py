"""Show a missing scheduled reading in a fictional experiment."""

from math import nan

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def main():
    hours = [0, 1, 2, 3, 4, 5, 6]
    control = [2.0, 2.2, 2.1, 2.3, 2.2, 2.3, 2.4]
    treatment = [2.0, 2.8, 3.6, nan, 4.8, 5.0, 5.1]

    figure, axis = plt.subplots(figsize=(5.2, 3.0), layout="constrained")
    axis.plot(hours, control, "s--", color="#365977", label="Control")
    axis.plot(hours, treatment, "o-", color="#8B3D20", label="Treatment")
    axis.axvline(3, color="#595959", linewidth=1, linestyle=":")
    axis.text(
        3, 0.96, "Treatment\nreading missing",
        transform=axis.get_xaxis_transform(), ha="center", va="top",
        fontsize=9, bbox={"facecolor": "white", "edgecolor": "none", "pad": 2},
    )
    axis.set(xlabel="Time (hours)", ylabel="Signal (a.u.)", xticks=hours, ylim=(1.7, 5.6))
    axis.legend(loc="upper left", frameon=False)
    figure.savefig("missing_measurement.pdf")
    plt.close(figure)


if __name__ == "__main__":
    main()
