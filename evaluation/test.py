from pathlib import Path
import sys

try:
    import pandas as pd
    import matplotlib.pyplot as plt
except ImportError as exc:
    print("필수 패키지가 없습니다:", exc)
    print("아래 명령으로 설치 후 다시 실행하세요:")
    print("pip install pandas matplotlib")
    sys.exit(1)

# Data extracted from the uploaded PDF
experiments = [f'Exp {i}' for i in range(1, 11)]

# Network load table from page 40
load_na = [383, 395, 394, 394, 381, 383, 398, 383, 385, 404]
load_ra = [118, 116, 112, 112, 113, 117, 123, 148, 289, 404]

# Network delay values from pages 44-45
delay_na = [0.730, 0.746, 0.737, 0.740, 0.718, 0.724, 0.734, 0.728, 0.720, 0.753]
delay_ra = [0.339, 0.463, 0.362, 0.497, 0.388, 0.360, 0.387, 0.391, 0.591, 0.753]


PALETTE = {
    "bg": "#fff9fb",
    "grid": "#e8dfe5",
    "na": "#7ec8e3",
    "ra": "#ff9bb3",
    "title": "#4c4c4c",
    "text": "#555555",
}

LEGEND_STYLE = {
    "fontsize": 17,
    "frameon": True,
    "facecolor": "#fffdfd",
    "edgecolor": "#d9cdd5",
    "framealpha": 1.0,
}

AXIS_LABEL_SIZE = 20
TICK_LABEL_SIZE = 16


def _apply_plot_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": PALETTE["bg"],
            "axes.facecolor": PALETTE["bg"],
            "axes.edgecolor": "#c8bfb4",
            "axes.labelcolor": PALETTE["text"],
            "xtick.color": PALETTE["text"],
            "ytick.color": PALETTE["text"],
            "axes.titleweight": "bold",
            "font.size": 12,
        }
    )


def main() -> None:
    _apply_plot_style()

    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    df = pd.DataFrame({
        "Experiment": experiments,
        "Na-ABR Load (kbytes)": load_na,
        "Ra-ABR Load (kbytes)": load_ra,
        "Na-ABR Delay (s)": delay_na,
        "Ra-ABR Delay (s)": delay_ra,
    })

    # Save source data
    csv_path = output_dir / "na-ra-abr-comparison-data.csv"
    df.to_csv(csv_path, index=False)

    # Create grouped bar chart for load
    x = range(len(experiments))
    width = 0.38

    plt.figure(figsize=(11, 5.5))
    bars_na_load = plt.bar(
        [i - width / 2 for i in x],
        load_na,
        width=width,
        label="Na-ABR",
        color=PALETTE["na"],
        edgecolor="#8fb3c7",
    )
    bars_ra_load = plt.bar(
        [i + width / 2 for i in x],
        load_ra,
        width=width,
        label="Ra-ABR",
        color=PALETTE["ra"],
        edgecolor="#dba7b7",
    )
    plt.xticks(list(x), experiments, fontsize=TICK_LABEL_SIZE)
    plt.yticks(fontsize=TICK_LABEL_SIZE)
    plt.ylabel("Average Load (kbytes)", fontsize=AXIS_LABEL_SIZE)
    plt.xlabel("Experiment Set", fontsize=AXIS_LABEL_SIZE)
    plt.grid(axis="y", color=PALETTE["grid"], linestyle="--", linewidth=0.8)
    plt.legend(**LEGEND_STYLE)
    plt.tight_layout()
    load_chart = output_dir / "na-ra-abr-load-comparison.png"
    plt.savefig(load_chart, dpi=200, bbox_inches="tight")
    plt.close()

    # Create grouped bar chart for delay
    plt.figure(figsize=(11, 5.5))
    bars_na_delay = plt.bar(
        [i - width / 2 for i in x],
        delay_na,
        width=width,
        label="Na-ABR",
        color=PALETTE["na"],
        edgecolor="#8fb3c7",
    )
    bars_ra_delay = plt.bar(
        [i + width / 2 for i in x],
        delay_ra,
        width=width,
        label="Ra-ABR",
        color=PALETTE["ra"],
        edgecolor="#dba7b7",
    )
    plt.xticks(list(x), experiments, fontsize=TICK_LABEL_SIZE)
    plt.yticks(fontsize=TICK_LABEL_SIZE)
    plt.ylabel("Average Delay (s)", fontsize=AXIS_LABEL_SIZE)
    plt.xlabel("Experiment Set", fontsize=AXIS_LABEL_SIZE)
    plt.grid(axis="y", color=PALETTE["grid"], linestyle="--", linewidth=0.8)
    plt.legend(**LEGEND_STYLE)
    plt.tight_layout()
    delay_chart = output_dir / "na-ra-abr-delay-comparison.png"
    plt.savefig(delay_chart, dpi=200, bbox_inches="tight")
    plt.close()

    # Create summary data using averages
    avg_df = pd.DataFrame({
        "Metric": ["Load (kbytes)", "Delay (s)"],
        "Na-ABR": [sum(load_na) / len(load_na), sum(delay_na) / len(delay_na)],
        "Ra-ABR": [sum(load_ra) / len(load_ra), sum(delay_ra) / len(delay_ra)],
    })
    avg_csv_path = output_dir / "na-ra-abr-summary.csv"
    avg_df.to_csv(avg_csv_path, index=False)

    # Create separate overall average charts by metric.
    avg_load_chart = output_dir / "na-ra-abr-overall-average-load.png"
    avg_delay_chart = output_dir / "na-ra-abr-overall-average-delay.png"

    load_avg_na = avg_df.loc[avg_df["Metric"] == "Load (kbytes)", "Na-ABR"].iloc[0]
    load_avg_ra = avg_df.loc[avg_df["Metric"] == "Load (kbytes)", "Ra-ABR"].iloc[0]
    delay_avg_na = avg_df.loc[avg_df["Metric"] == "Delay (s)", "Na-ABR"].iloc[0]
    delay_avg_ra = avg_df.loc[avg_df["Metric"] == "Delay (s)", "Ra-ABR"].iloc[0]

    fig_load, ax_load = plt.subplots(figsize=(6.2, 4.8), facecolor=PALETTE["bg"])
    ax_load.bar(
        ["Na-ABR", "Ra-ABR"],
        [load_avg_na, load_avg_ra],
        color=[PALETTE["na"], PALETTE["ra"]],
        edgecolor=["#8fb3c7", "#dba7b7"],
    )
    ax_load.set_ylabel("kbytes", color=PALETTE["text"], fontsize=AXIS_LABEL_SIZE)
    ax_load.tick_params(axis="both", labelsize=TICK_LABEL_SIZE)
    ax_load.grid(axis="y", color=PALETTE["grid"], linestyle="--", linewidth=0.8)
    fig_load.tight_layout()
    fig_load.savefig(avg_load_chart, dpi=200, bbox_inches="tight")
    plt.close(fig_load)

    fig_delay, ax_delay = plt.subplots(figsize=(6.2, 4.8), facecolor=PALETTE["bg"])
    ax_delay.bar(
        ["Na-ABR", "Ra-ABR"],
        [delay_avg_na, delay_avg_ra],
        color=[PALETTE["na"], PALETTE["ra"]],
        edgecolor=["#8fb3c7", "#dba7b7"],
    )
    ax_delay.set_ylabel("seconds", color=PALETTE["text"], fontsize=AXIS_LABEL_SIZE)
    ax_delay.tick_params(axis="both", labelsize=TICK_LABEL_SIZE)
    ax_delay.grid(axis="y", color=PALETTE["grid"], linestyle="--", linewidth=0.8)
    fig_delay.tight_layout()
    fig_delay.savefig(avg_delay_chart, dpi=200, bbox_inches="tight")
    plt.close(fig_delay)

    print(
        f"Created:\n{csv_path}\n{load_chart}\n{delay_chart}\n{avg_csv_path}\n{avg_load_chart}\n{avg_delay_chart}"
    )


if __name__ == "__main__":
    main()
