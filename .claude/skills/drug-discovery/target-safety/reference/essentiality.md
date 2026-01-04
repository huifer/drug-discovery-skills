# Gene Essentiality Reference

Comprehensive reference for assessing gene essentiality in drug discovery.

## Overview

**Gene essentiality** refers to whether a gene is required for organismal survival. Essential genes represent higher safety risks for therapeutic targeting.

## Essentiality Definitions

### Organismal Essentiality

| Type | Definition | Safety Implication |
|------|------------|-------------------|
| **Essential** | Loss causes embryonic lethality | High risk |
| **Likely essential** | Loss causes severe phenotypes | Medium-high risk |
| **Non-essential** | Loss tolerated | Lower risk |

### Context-Dependent Essentiality

| Context | Definition | Therapeutic Window |
|---------|------------|-------------------|
| **Cell line essential** | Required for cancer cell survival | Oncology opportunity |
| **Tissue-specific** | Required in specific tissue | Localized risk |
| **Inducible** | Essential only under stress | Conditional targeting |

## Essentiality Data Sources

### DepMap (Cancer Dependency Map)

**CRISPR knockout screens in 1000+ cancer cell lines**:

| Metric | Interpretation |
|--------|----------------|
| CERES score | Dependency score (< -0.5 = essential) |
| Chronos score | Alternative dependency metric |
| Expression correlation | Does expression predict dependency? |

**Access**: depmap.org

### Project Achilles

**Genome-scale loss-of-function screens**:

| Cell line type | Count |
|----------------|-------|
| Solid tumors | ~800 |
| Hematologic | ~200 |
| Normal | ~50 |

### OGEE (Online GEne Essentiality)

**Curated database of essential genes**:

| Species | Essential genes | Non-essential |
|---------|-----------------|---------------|
| Human | ~2,000 | ~15,000 |
| Mouse | ~1,800 | ~15,000 |
| Yeast | ~1,100 | ~5,000 |

**Access**: ogee.org

## Species Comparison

### Cross-Species Conservation

| Species | Essential | Interpretation for humans |
|---------|-----------|---------------------------|
| Human (CRISPR) | Yes | Likely essential |
| Mouse (KO) | Yes | Likely essential |
| Rat (KO) | Yes | Likely essential |
| Zebrafish | Variable | Moderate evidence |
| Fly/yeast | Variable | Weak evidence |

### Species-Specific Essentiality

| Gene | Human | Mouse | Interpretation |
|------|-------|-------|----------------|
| PCSK9 | Non-essential | Non-essential | Safe to inhibit |
| EGFR | Likely | Essential (homozygous) | Partial inhibition OK |
| BCR-ABL | Non-essential | Non-essential | Cancer-specific |

## Tissue-Specific Essentiality

### GTEx Expression Analysis

**High expression in critical tissues = safety concern**:

| Tissue | Risk level | Monitoring |
|--------|------------|------------|
| Heart | High | ECG, cardiac enzymes |
| CNS | High | Neurological assessment |
| Liver | Medium | LFTs |
| Kidney | Medium | Renal function |
| Lung | Medium | Pulmonary function |
| Skin | Low | Dermatologic exam |

### Single-Cell Essentiality

**Cell-type specific dependencies**:

| Approach | Application |
|----------|-------------|
| CRISPR screens in primary cells | Tissue-specific essentiality |
| Perturb-seq | Single-cell resolution |
| Spatial transcriptomics | Localization |

## Haploinsufficiency

### Definition

**Haploinsufficiency**: One functional copy is insufficient for normal function

| Gene status | Haploinsufficient | Safety implication |
|-------------|-------------------|-------------------|
| LOF intolerant (pLI > 0.9) | Yes | High risk |
| pLI 0.1-0.9 | Variable | Medium risk |
| pLI < 0.1 | No | Lower risk |

**Data source**: gnomAD constraint metrics

### Dosage Sensitivity

| Dosage change | Clinical consequence | Target strategy |
|---------------|---------------------|-----------------|
| Haploinsufficient | Disease phenotype | Avoid inhibition |
| Triplosensitive | Disease phenotype | Avoid activation |
| Tolerated | No phenotype | Proceed |

## Synthetic Lethality

### Definition

**Synthetic lethality**: Loss of both genes is lethal, but loss of either alone is viable

**Therapeutic application**:
- Target gene B in cells where gene A is mutated
- Cancer-specific vulnerabilities

| Context | Example |
|---------|---------|
| BRCA1/2 mutation | PARP inhibitors |
| ARID1A mutation | EZH2 inhibitors |
| VHL loss | HIF2α inhibitors |

### Synthetic Lethal Screening

| Approach | Description |
|----------|-------------|
| CRISPR double KO | Systematic pairwise screening |
| Chemical genetics | Small molecule + gene KO |
| Computational | Prediction from interaction networks |

## Essentiality Assessment Framework

### Risk Classification

| Category | Criteria | Example |
|----------|----------|---------|
| **High risk** | Essential in multiple species | Cell cycle genes |
| **Medium-high** | Essential in one species | Growth factor receptors |
| **Medium** | Haploinsufficient | Metabolic enzymes |
| **Low** | Non-essential | Immune checkpoints |
| **Context-dependent** | Essential in specific context | Tissue-specific genes |

### Go/No-Go Criteria

| Essentiality | Condition | Decision |
|--------------|-----------|----------|
| Essential (homozygous) | Broad expression | No-go |
| Essential (homozygous) | Tissue-restricted | Consider with caution |
| Non-essential | Any | Go |
| Cancer-specific | Oncology only | Go |

## Data Integration

### Multi-Source Evidence

| Source | Weight | Caveats |
|--------|--------|---------|
| Human genetics | High | Population variation |
| Mouse knockout | High | Species differences |
| Cell line screens | Medium | Context-specific |
| Essentiality predictions | Low | Computational |

### Confidence Levels

| Level | Criteria |
|-------|----------|
| Definitive | Consistent across species + human data |
| Strong | Mouse KO + human constraint |
| Moderate | Cell line data only |
| Preliminary | Computational predictions |

## References

1. Wang T, et al. *Science* 2015 - "Identification and characterization of essential genes"
2. Tsherniak A, et al. *Cell* 2017 - "Defining a cancer dependency map"
3. Hart T, et al. *Cell Reports* 2015 - "Evaluation and design of genome-wide CRISPR screens"
4. Karczewski KJ, et al. *Nature* 2020 - "The mutational constraint spectrum"
