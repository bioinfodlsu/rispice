import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

def parse_args():
    parser = argparse.ArgumentParser(
        prog="python -m scripts.analysis.visualize.gwas.local_manhattan",
        description="Generate local manhattan plot for your GWAS results.",
    )
    parser.add_argument(
        "-f",
        "--file",
        required=True,
        help="Path to the TSV file to be read.",
    )
    parser.add_argument(
        "--chr",
        required=True,
        help="Target chromosome.",
    )
    parser.add_argument(
        "--start",
        type=int,
        required=True,
        help="Start base pair position (bp).",
    )
    parser.add_argument(
        "--end",
        type=int,
        required=True,
        help="End base pair position (bp).",
    )
    parser.add_argument(
        "--lead",
        default=None,
        help="Key of the lead SNP to be annotated.",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        required=True,
        help="Significance threshold raw p-value.",
    )
    parser.add_argument(
        "-o",
        "--output_file",
        required=True,
        help="Path to the output image file.",
    )
    parser.add_argument(
        "-t",
        "--title",
        help="Plot title. (Default: output filename)",
    )
    return parser.parse_args()

args = parse_args()
print(args)

THRESHOLD_LOG = -np.log10(args.threshold)
START_MB = args.start / 1_000_000
END_MB = args.end / 1_000_000

# Load file
df = pd.read_csv(args.file, sep="\t")

# Pre-process
df = df.dropna(subset=['p'])
df['logp'] = -np.log10(df['p'])
df['Mb'] = df['bp'] / 1e6

locus_df = df[
    (df["Chr"].astype(str).str.strip() == str(args.chr).strip()) & 
    (df['Mb'] >= START_MB) & 
    (df['Mb'] <= END_MB)
].copy()

lead_snp_df = locus_df[locus_df['SNP'] == args.lead]
background_snps_df = locus_df[locus_df['SNP'] != args.lead]

# Visualize
print(f"Generating Local Locus Plot for Chr{args.chr}:{args.start}-{args.end}...")
sns.set_theme(style="whitegrid", font="Open Sans")

fig, ax = plt.subplots(figsize=(8, 6)) 
sns.scatterplot(
    data=background_snps_df, 
    x='Mb',
    y='logp', 
    color="#1A5276",
    alpha=0.6, 
    edgecolor=None, 
    s=35,
    ax=ax
)

if not lead_snp_df.empty:
    sns.scatterplot(
        data=lead_snp_df,
        x='Mb',
        y='logp',
        color="#E74C3C",
        edgecolor="black",
        linewidth=1.2,
        ax=ax
    )

plt.axhline(y=THRESHOLD_LOG, color='red', linestyle='--', linewidth=1.5, label='Threshold')
plt.xlabel(f"Genomic Position on Chr{args.chr} (Mb)", fontweight='semibold')
plt.ylabel(r"$-\log_{10}(P)$", fontweight='semibold')

ax.set_xlim(START_MB, END_MB)

if args.title:
    title = args.title
    ax.set_title(title, fontweight="semibold")

plt.tight_layout()

# Save results
output_file = Path(args.output_file)
output_file.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(output_file, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved results to {output_file}")
