# Processed Data for Figures

This directory contains the processed data files used to generate the figures in the RiSPICE manuscript.

**Note:** Before reproducing the figures, download the empirical background distribution as described in the [Installation Guide](https://github.com/bioinfodlsu/rispice/wiki/1.-Installation). Use the **1000 bp adapter** for the provided commands.


## Figure 2. Regional Association Plot for Heat Tolerance-Associated Locus

**File:** `fig2.tsv`

Contains the Heat Tolerance GWAS results filtered to the chromosome 7 interval Chr7:29,067,638–29,223,510, comprising 1,071 SNPs.

**To reproduce:**

```bash
python -m scripts.analysis.visualize.gwas.local_manhattan \
    -f figures/data/fig2.tsv \
    -o .figures/paper/fig2.png \
    --chr 7 \
    --start 29067638 \
    --end 29223510 \
    --lead "Chr7:29140282_AG" \
    --threshold 2.29e-6
```

## Figure 3. Per-Feature Scores of Heat Tolerance-Associated Variants

**File:** `fig3.tsv`

Contains the Per-Feature Scores of promoter SNPs within the heat tolerance-associated interval Chr7:29,067,638–29,223,510 that passed the significance threshold of 0.05.

**To reproduce:**

```bash
python -m scripts.analysis.visualize.prioritization.per_feature_scores \
    -i figures/data/fig3.tsv \
    -o .figures/paper/fig3.png \
    --threshold_dir .data/stat_sig/1000/per_feature \
    --height 9
```

## Figure 4. Overall Scores of DEP1 Promoter Variants

**File:** `fig4.tsv`

Contains the Overall Scores of 37 SNPs within the DEP1 promoter region.

**To reproduce:**

```bash
python -m scripts.analysis.visualize.prioritization.top_variants \
    -i figures/data/fig4.tsv \
    -o .figures/paper/fig4.png \
    --width 9
```

## Figure 5. Per-Feature Scores of Prioritized DEP1 Promoter Variants

**File:** `fig5.tsv`

Contains the Per-Feature Scores of the five highest-ranked DEP1 promoter variants based on their Overall Scores.

**To reproduce:**

```bash
python -m scripts.analysis.visualize.prioritization.per_feature_scores \
    -i figures/data/fig5.tsv \
    -o .figures/paper/fig5.png \
    --threshold_dir .data/stat_sig/1000/per_feature \
    --height 5
```

## Figure 6. In Silico Saturation Mutagenesis of the DEP1 Promoter

In silico saturation mutagenesis results for the 100 bp region centered on the DEP1 promoter SNP Chr9:16410405_CT.

**Files:**

- `fig6.tsv` – Overall Scores for each possible allele (A, C, G, and T) at each SNP position, including cumulative and maximum-effect values used in the line plot.
- `fig6_sig.tsv` – Boolean matrix indicating whether each allele passed the significance threshold.

**To reproduce:**

Heatmap:

```bash
python -m scripts.analysis.visualize.prioritization.mutagenesis_heatmap \
    -i figures/data/fig6.tsv \
    -s figures/data/fig6_sig.tsv \
    -o .figures/paper/fig6_heatmap.png
```

Line plot:

```bash
python -m scripts.analysis.visualize.prioritization.mutagenesis_max_effect \
    -i figures/data/fig6.tsv \
    -t .data/stat_sig/1000/thresholds.tsv \
    -o .figures/paper/fig6_line.png
```

## Figure 7. Per-Feature Scores of OsHAK1 Promoter Variants

**File:** `fig7.tsv`

Contains the Per-Feature Scores of the five OsHAK1 promoter variants that passed the significance threshold of 0.05.

**To reproduce:**

```bash
python -m scripts.analysis.visualize.prioritization.per_feature_scores \
    -i figures/data/fig7.tsv \
    -o .figures/paper/fig7.png \
    --threshold_dir .data/stat_sig/1000/per_feature \
    --height 5
```

## Figure 8. In Silico Saturation Mutagenesis of the OsHAK1 Promoter

In silico saturation mutagenesis results for the 100 bp region centered on the OsHAK1 promoter SNP Chr4:19884685_CA.

**Files:**

- `fig8.tsv` – Overall Scores for each possible allele (A, C, G, and T) at each SNP position, including cumulative and maximum-effect values used in the line plot.
- `fig8_sig.tsv` – Boolean matrix indicating whether each allele passed the significance threshold.

**To reproduce:**

Heatmap:

```bash
python -m scripts.analysis.visualize.prioritization.mutagenesis_heatmap \
    -i figures/data/fig8.tsv \
    -s figures/data/fig8_sig.tsv \
    -o .figures/paper/fig8_heatmap.png
```

Line plot:

```bash
python -m scripts.analysis.visualize.prioritization.mutagenesis_max_effect \
    -i figures/data/fig8.tsv \
    -t .data/stat_sig/1000/thresholds.tsv \
    -o .figures/paper/fig8_line.png
```