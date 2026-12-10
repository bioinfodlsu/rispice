import argparse
import pandas as pd
from pathlib import Path

import seaborn as sns
import matplotlib.pyplot as plt

def parse_args():
    parser = argparse.ArgumentParser(
        prog="python -m scripts.analysis.visualize.prioritization.mutagenesis_max_effect",
        description="Generate a maximum variant effect plot from mutagenesis analysis results."
    )

    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Path to the mutagenesis analysis TSV file.",
    )

    parser.add_argument(
        "-t",
        "--thresholds",
        required=True,
        help=(
            "Path to the thresholds.tsv file containing empirical "
            "genome-wide significance thresholds."
        ),
    )

    parser.add_argument(
        "-o",
        "--output_file",
        required=True,
        help="Path to the output image file.",
    )

    parser.add_argument(
        "--title",
        help="Title of the plot (default: output filename).",
    )

    parser.add_argument(
        "-y",
        "--y_label",
        default="Max Overall Score",
        help="Label for the y-axis (default: %(default)s).",
    )

    parser.add_argument(
        "-x",
        "--x_label",
        default="REF Alleles",
        help="Label for the x-axis (default: %(default)s).",
    )

    parser.add_argument(
        "-s",
        "--significance",
        default=0.1,
        type=float,
        help="Significance level to annotate (default: %(default)s).",
    )

    return parser.parse_args()

args = parse_args()
print(args)

output_file = Path(args.output_file)
df = pd.read_csv(args.input, sep="\t")
print(df)

threshold_df = pd.read_csv(args.thresholds, sep="\t")
threshold = threshold_df[threshold_df["significance_lvl"] == args.significance].to_dict(orient='records')[0]
sig_line = threshold["score"]
print("significance threshold ({0}): {1}".format(args.significance, sig_line))

# plot
print(f"Plotting the data...")
sns.set_theme(style="white", font="Open Sans")
plt.figure(figsize=(25, 4))

ax = sns.lineplot(data=df, x="id", y="max_effect", marker="o")

# Replace x-axis ticks with ref alleles
plt.xticks(ticks=range(len(df)), labels=df["ref"].astype(str).tolist())
ax.tick_params(axis="x", labelrotation=0, labelsize=15)
ax.tick_params(axis="y", labelsize=14)

for tick in ax.get_xticklabels():
    tick.set_fontweight("semibold")
for tick in ax.get_yticklabels():
    tick.set_fontweight("semibold")

# Add significance line if there are significant points
if sig_line is not None:
    ax.axhline(y=sig_line, color="red", linestyle="--", linewidth=2)

ax.set_xlabel(args.x_label, weight="semibold", labelpad=15, fontsize=24)
ax.set_ylabel(args.y_label, weight="semibold", labelpad=18, fontsize=18)

if args.title:
    title = args.title
    ax.set_title(title, fontweight="semibold")

# Save to file
output_file.parent.mkdir(parents=True, exist_ok=True)

print(f"Saving results to {output_file}")
plt.margins(x=0)  # Removes left/right margin
plt.tight_layout()
plt.savefig(output_file, dpi=300)
plt.close()