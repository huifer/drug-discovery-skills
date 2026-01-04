# Scoring Functions Reference

Molecular docking scoring functions for binding affinity prediction.

## Overview

Scoring functions estimate the binding affinity of a ligand to a protein target. No single function is perfect - consensus scoring is recommended.

## Scoring Function Categories

### 1. Force Field-Based

Calculate energy using molecular mechanics force fields.

| Function | Description | Pros | Cons |
|----------|-------------|------|------|
| AutoDock Vina | Empirical + knowledge | Fast, widely used | Limited accuracy |
| DOCK | Force field + desolvation | Customizable | Slower |
| GOLD | Genetic algorithm + scoring | Good pose sampling | Commercial |

### 2. Knowledge-Based

Derived from statistical analysis of protein-ligand complexes.

| Function | Description | Pros | Cons |
|----------|-------------|------|------|
| DrugScore | Pairwise potentials | Fast | Training set dependent |
| PMF | Potential of mean force | Simple | Limited accuracy |

### 3. Empirical

Parameterized to fit experimental binding data.

| Function | Description | Pros | Cons |
|----------|-------------|------|------|
| ChemScore | Regression fit | Good ranking | Limited transferability |
| PLP | Piecewise linear potential | Fast | Simplified |
| LUDI | Hydrogen bonding focused | Intuitive | Limited scope |

### 4. Machine Learning

Data-driven approaches using neural networks.

| Function | Description | Pros | Cons |
|----------|-------------|------|------|
| GNINA | Graph neural network | Best accuracy | Requires GPU |
| OnionNet | CNN-based | Good for diverse targets | Training intensive |
| Pafnucy | 3D CNN | State-of-art | Computationally expensive |

## Vina Scoring Function

Most commonly used scoring function.

### Equation

```
Score = ΔG = ΔG_gauss1 + ΔG_gauss2 + ΔG_repulsion + ΔG_hydrophobic + ΔG_hbond + ΔG_rotors
```

### Components

| Component | Formula | Weight |
|-----------|---------|--------|
| gauss1 | w₁ × exp(-d²/2σ₁²) | -0.035579 |
| gauss2 | w₂ × exp(-d²/2σ₂²) | -0.005156 |
| repulsion | d < 0 Å: w₃ × d² | 0.840245 |
| hydrophobic | f(d) × N_rotors | -0.035069 |
| hbond | f(d, angles) × N_hb | -0.587439 |
| rotors | N_rotors × w₅ | 0.05846 |
| intra | | +0.05846 (intra-ligand) |

### Typical Score Ranges

| kcal/mol | Interpretation |
|-----------|----------------|
| ≤ -10 | Excellent (rare) |
| -8 to -10 | Very good |
| -7 to -8 | Good |
| -6 to -7 | Moderate |
| -5 to -6 | Weak |
| > -5 | Poor |

## GNINA Scoring

Deep learning-based scoring using convolutional neural networks.

### Advantages

- Higher accuracy than classical scoring
- Better rank ordering
- Considers protein flexibility implicitly

### Usage

```bash
gnina -r receptor.pdbqt \
      -l ligand.pdbqt \
      --scoring vinardo \
      --score_only
```

### Output

| Score Type | Description |
|------------|-------------|
| cnn_affinity | CNN-predicted affinity |
| cnn_variance | Prediction uncertainty |
| vinardo | Hybrid Vina/CNN score |

## Consensus Scoring

Combine multiple scoring functions for improved accuracy.

### Methods

1. **Rank averaging**: Average rank across methods
2. **Score averaging**: Average normalized scores
3. **Voting**: Majority vote for selection

### Implementation

```python
def consensus_score(scores_dict):
    """Calculate consensus score."""
    # Normalize each scoring function
    normalized = {}
    for method, scores in scores_dict.items():
        min_val, max_val = min(scores), max(scores)
        normalized[method] = [
            (s - min_val) / (max_val - min_val)
            for s in scores
        ]

    # Average across methods
    consensus = []
    for i in range(len(scores)):
        avg = sum(n[method][i] for method in normalized) / len(normalized)
        consensus.append(avg)

    return consensus
```

### Recommended Combination

| Set | Methods |
|-----|---------|
| Minimal | Vina + GNINA |
| Standard | Vina + SMINA + GNINA + ChemScore |
| Comprehensive | Vina + SMINA + GNINA + DrugScore + PLP |

## Ligand Efficiency Metrics

### LE (Ligand Efficiency)

```
LE = Binding Affinity / Heavy Atoms
```

**Good**: ≥ 0.3 kcal/mol/atom

### LLE (Lipophilic Ligand Efficiency)

```
LLE = Binding Affinity - LogP
```

**Good**: ≥ 6

### FQ (Fit Quality)

```
FQ = Heavy Atoms / Binding Affinity
```

**Good**: ≤ 20 atoms/kcal/mol

### SE (Size-Independent Efficiency)

```
SE = LE / Heavy Atoms^0.3
```

**Good**: ≥ 0.15

## Rescoring

Re-score docked poses with alternative scoring functions.

### Workflow

```
1. Dock with Vina (fast)
2. Extract top N poses
3. Re-score with GNINA (accurate)
4. Rank by consensus
5. Visual inspection
```

### Tools

| Tool | Primary Scoring | Rescoring |
|------|-----------------|-----------|
| Vina | Vina score | - |
| SMINA | Vina, Vinardo, NN score | Multiple |
| GNINA | CNN affinity | - |
| DOCK6 | Grid score, Amber score | Flexible |

## Validation

### Cross-Docking

Redock co-crystal ligands to validate scoring.

**Metrics**:
- RMSD ≤ 2.0 Å (pose prediction)
- R² ≥ 0.5 (affinity prediction)
- Spearman ρ ≥ 0.5 (ranking)

### Enrichment

Measure ability to distinguish actives from decoys.

```
EF = (Hit_rate_top_x% / Hit_rate_total) × 100
```

**Good**: EF₁% > 30

## Best Practices

1. **Validate protocol**: Re-dock known ligands
2. **Use consensus**: Multiple scoring functions
3. **Check poses**: Visual inspection of top hits
4. **Consider efficiency**: LE/LLE for prioritization
5. **Account for water**: Key structural waters
6. **Beware of bias**: Training set effects

## Common Pitfalls

| Issue | Solution |
|-------|----------|
| Poor pose | Check binding site definition |
| Low scores | Verify ligand preparation |
| Inconsistent ranking | Use consensus scoring |
| Overfitting | Validate on external set |
| Water effects | Include/exclude explicitly |

## References

- Trott O, Olson AJ. AutoDock Vina. J Comput Chem 2010.
- McNutt A, et al. FRED and HYDRE. J Chem Inf Model 2021.
- Ragoza M, et al. GNINA. Bioinformatics 2021.
