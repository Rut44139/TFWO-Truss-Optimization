"""Reproduce Table 8 and Figures 6, 8, 10 and 12 of the TFWO truss study.

The script reads the full-precision histories in Supplementary File S1 or
the archived MATLAB results when run from the study repository.
"""
import argparse
import csv
import io
from pathlib import Path
from zipfile import ZipFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter, MaxNLocator
import numpy as np

CASES = {10: (6, 150), 25: (8, 100), 200: (10, 180), 72: (12, 80)}
SEEDS = range(1, 21)
HISTORY_FIELDS = ("bars", "seed", "iteration", "best_feasible_weight_lb", "cumulative_evaluations")


def write_csv(path, header, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def load_archive(path):
    from scipy.io import loadmat
    runs = {}
    with ZipFile(path) as archive:
        for bars in CASES:
            for seed in SEEDS:
                name = f"truss{bars}_seed{seed}.mat"
                data = loadmat(io.BytesIO(archive.read(name)), simplify_cells=True)["result"]
                history = np.asarray(data["history"], dtype=float)
                if (int(data["seed"]) != seed or not data["bestFeasibleReport"]["feasible"]
                        or data["model"] != f"{bars}-bar truss"):
                    raise ValueError(f"Unexpected run identity or infeasible final design in {name}")
                if (history[-1, 2] != data["bestFeasibleWeight"]
                        or history[-1, 3] != data["evaluations"]):
                    raise ValueError(f"Final archive and history disagree in {name}")
                runs[bars, seed] = history[:, [0, 2, 3]]
    return runs


def load_csv(path):
    runs = {}
    with path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            key = (int(row["bars"]), int(row["seed"]))
            runs.setdefault(key, []).append([int(row["iteration"]),
                                             float(row["best_feasible_weight_lb"]),
                                             int(row["cumulative_evaluations"])])
    return {key: np.asarray(values) for key, values in runs.items()}


def validate(runs):
    if set(runs) != {(bars, seed) for bars in CASES for seed in SEEDS}:
        raise ValueError("Expected seeds 1 to 20 in all four benchmarks.")
    for (bars, seed), history in runs.items():
        count = CASES[bars][1]
        if (history.shape != (count, 3) or not np.isfinite(history).all()
                or not np.array_equal(history[:, 0], np.arange(1, count + 1))
                or (history[:, 1:] <= 0).any() or (np.diff(history[:, 1]) > 0).any()
                or (np.diff(history[:, 2]) <= 0).any()
                or (history[:, 2] != np.floor(history[:, 2])).any()):
            raise ValueError(f"Invalid best-feasible history or evaluation counts: {bars}-bar, seed {seed}")


def plot_case(path, figure, seed, iterations, best, quartiles):
    dark = "#174e76"
    band = "#bdd6e8"
    black = "#352e2e"
    plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
                         "font.size": 10, "axes.labelsize": 10.5, "pdf.fonttype": 42, "svg.fonttype": "path",
                         "axes.unicode_minus": False, "axes.spines.right": False, "axes.spines.top": False,
                         "svg.hashsalt":"TFWO-truss-study", "savefig.facecolor": "white"})
    fig, axes = plt.subplots(1, 2, figsize=(6.25, 2.70), gridspec_kw={"width_ratios": [1.14, 1.]})
    fig.subplots_adjust(left=.125, right=.984, bottom=.20, top=.72, wspace=.33)
    for ax, start, title in zip(axes, (0, 3*len(iterations)//4), ("Full history", "Final quarter")):
        t = iterations[start:]
        q1, median, q3 = quartiles[:, start:]
        ax.fill_between(t, q1, q3, step="post", color=band, edgecolor="none", zorder=1)
        ax.step(t, median, where="post", color=dark, linewidth=1.65, zorder=3)
        ax.step(t, best[start:], where="post", color=black, linewidth=1.3, linestyle=(0, (4, 2.1)), zorder=4)
        ax.plot(t[-1], median[-1], "o", ms=3, color=dark, clip_on=False)
        ax.plot(t[-1], best[-1], "s", ms=2.7, color=black, clip_on=False)
        ax.set_xlim(t[0], t[-1])
        lo = min(best[start:].min(), q1.min()); hi = max(best[start:].max(), q3.max())
        pad = max(.085*(hi-lo), np.finfo(float).eps)
        ax.set_ylim(lo-pad, hi+pad)
        default_ticks = MaxNLocator(nbins=4, integer=True).tick_values(t[0], t[-1])
        ticks = [t[0], *[v for v in default_ticks if t[0]+.12*(t[-1]-t[0]) < v < t[-1]-.12*(t[-1]-t[0])], t[-1]]
        ax.set_xticks(ticks)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=4))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda val, _: f"{val:,.0f}" if hi-lo>=6 else f"{val:,.1f}"))
        ax.tick_params(length=3, width=.65, color="#555555", labelsize=9)
        ax.set_axisbelow(True)
        ax.grid(axis="y", linewidth=.45, color="#dadada")
        ax.set_title(title, fontweight="normal", size=10.2, pad=4)
        ax.set_xlabel("Iteration", labelpad=2)
        for spine in ax.spines.values():
            spine.set_linewidth(.65)
    axes[0].set_ylabel("Best feasible weight (lb)", labelpad=3)
    handles = [Line2D([], [], color=dark, lw=1.65, label="Median (20 runs)"),
               Patch(facecolor=band, label="25th–75th percentiles"),
               Line2D([], [], color=black, lw=1.3, linestyle=(0,(4,2.1)), label=f"Best final run (seed {seed})")]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(.52,.987), ncol=3, frameon=False,
               handlelength=1.8, columnspacing=1.2, handletextpad=.45, fontsize=9.2)
    for ext in ("pdf", "png", "svg"):
        fig.savefig(path / f"Figure_{figure:02d}.{ext}", dpi=420)
    plt.close(fig)


def analyze(runs, output, export_histories):
    validate(runs)
    output.mkdir(parents=True, exist_ok=True)
    endpoints, pointwise, stats = [], [], []
    for bars, (figure, count) in CASES.items():
        weights = np.array([runs[bars, seed][:, 1] for seed in SEEDS])
        finals = weights[:, -1]
        winner_index = int(np.argmin(finals))
        winner = list(SEEDS)[winner_index]
        iterations = np.arange(1, count + 1)
        quartiles = np.quantile(weights, [.25, .5, .75], axis=0, method="linear")
        q1, median, q3 = quartiles[:, -1]
        sd = np.std(finals, ddof=1)
        mean = np.mean(finals)
        stats.append([bars, len(finals), finals.min(), q1, median, q3, q3-q1, mean, sd,
                      100*sd/mean, finals.max(), winner, int(runs[bars, winner][-1, 2]), count])
        for i, seed in enumerate(SEEDS):
            endpoints.append([bars, seed, finals[i], int(runs[bars, seed][-1, 2]), count])
        for t, lo, mid, hi, best in zip(iterations, *quartiles, weights[winner_index]):
            pointwise.append([bars, t, len(finals), lo, mid, hi, winner, best])
        plot_case(output, figure, winner, iterations, weights[winner_index], quartiles)
    write_csv(output/"table8.csv", ["bars", "runs", "best_lb", "q1_lb", "median_lb", "q3_lb", "iqr_lb",
              "mean_lb", "sample_sd_lb", "cv_percent", "worst_lb", "best_seed", "best_run_evaluations", "iterations_per_run"], stats)
    write_csv(output/"run_endpoints.csv", ["bars", "seed", "final_best_feasible_weight_lb", "total_evaluations", "iterations"], endpoints)
    write_csv(output/"convergence_quantiles.csv", ["bars","iteration","runs","q1_lb","median_lb","q3_lb",
              "best_final_seed","best_final_seed_weight_lb"], pointwise)
    if export_histories:
        write_csv(output/"run_histories.csv", HISTORY_FIELDS,
                  ([bars, seed, int(t), w, int(e)] for (bars, seed), hist in runs.items() for t, w, e in hist))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--archive", type=Path, help="full_20_seed_MATLAB_run_data.zip from the study repository")
    group.add_argument("--histories", type=Path, help="CSV of per-seed iteration histories from Supplementary File S1")
    parser.add_argument("--output", type=Path, default=Path("reproduced"))
    args = parser.parse_args()
    if args.archive is None and args.histories is None:
        script = Path(__file__).resolve()
        histories = script.with_name("run_histories.csv")
        archive = script.parents[1] / "results/reference_results/full_20_seed_MATLAB_run_data.zip"
        if histories.is_file():
            args.histories = histories
        elif archive.is_file():
            args.archive = archive
        else:
            parser.error("Supply --histories run_histories.csv or --archive full_20_seed_MATLAB_run_data.zip")
    runs = load_archive(args.archive) if args.archive is not None else load_csv(args.histories)
    analyze(runs, args.output, export_histories=args.archive is not None)
