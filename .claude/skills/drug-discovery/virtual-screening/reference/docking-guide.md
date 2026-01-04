# Molecular Docking Guide

Comprehensive guide for molecular docking in drug discovery.

## Overview

Molecular docking predicts how a small molecule binds to a protein target and estimates binding affinity.

**Key concepts**:
- **Binding site**: Region where ligand binds
- **Pose**: 3D orientation of ligand in binding site
- **Scoring function**: Mathematical estimate of binding affinity
- **Conformational flexibility**: Ability of molecules to change shape

## Docking Workflow

### 1. Target Preparation

#### Retrieve Structure

**Sources**:
| Source | URL | Quality |
|--------|-----|---------|
| PDB | https://www.rcsb.org/ | Experimental |
| AlphaFold DB | https://alphafold.ebi.ac.uk/ | Predicted |

**Selection criteria**:
- Resolution ≤ 2.5 Å (X-ray)
- Bound to inhibitor or substrate
- No missing residues in binding site
- Relevant conformation (active/inactive)

#### Prepare Structure

```bash
# Using PyMOL
remove solvent
remove chains not near binding site
add hydrogens
fix missing atoms
optimize hydrogen bonding

# Using pdb4pdb
wget https://pdb4dep.rsc.org/submit -O file.pdb
```

#### Define Binding Site

**Methods**:
1. **Co-crystal ligand**: Use ligand coordinates
2. **Known residues**: Center on key residues
3. **Pocket detection**: Use fpocket, DoGSiteScorer
4. **Literature**: Use published site coordinates

**Common binding sites**:

| Target | Pocket Center (x, y, z) | Size (Å) |
|--------|------------------------|----------|
| EGFR (1M17) | (10.5, 20.3, 15.8) | 20×20×20 |
| KRAS (4DSO) | (-5.2, 14.3, 22.1) | 15×15×15 |
| BCR-ABL (2HYY) | (5.8, 12.3, -8.2) | 18×18×18 |
| CDK2 (1HCL) | (15.2, 25.8, 3.5) | 16×16×16 |

### 2. Ligand Preparation

#### Generate 3D Conformations

```python
from rdkit import Chem
from rdkit.Chem import AllChem

# SMILES to 3D
mol = Chem.MolFromSmiles('CC1=CC=C(C=C1)CNC')
mol = Chem.AddHs(mol)
AllChem.EmbedMolecule(mol)
AllChem.MMFFOptimizeMolecule(mol)
```

#### Generate Tautomers/Protomers

```python
from rdkit.Chem import MolStandardize

# Enumerate tautomers
tautomer_enumerator = MolStandardize.TautomerEnumerator()
tautomers = tautomer_enumerator.Enumerate(mol)
```

#### Energy Minimization

```python
# MMFF94 force field
AllChem.MMFFOptimizeMolecule(mol, maxIters=200)

# UFF force field
AllChem.UFFOptimizeMolecule(mol)
```

#### Format Conversion

```bash
# SDF to PDBQT (Vina format)
obabel -ismi compounds.smi -opdbqt -h -m

# Using Meeko (recommended for Vina)
python -m meeko input.sdf -o output.pdbqt
```

### 3. Docking Setup

#### AutoDock Vina Configuration

```
receptor = protein.pdbqt
ligand = ligand.pdbqt

center_x = 10.5
center_y = 20.3
center_z = 15.8

size_x = 20
size_y = 20
size_z = 20

num_modes = 10
exhaustiveness = 8
```

#### Grid Box Guidelines

| Target Type | Box Size | Notes |
|-------------|----------|-------|
| Defined pocket | 15-20 Å | Standard kinase pocket |
| Large pocket | 20-25 Å | Allosteric sites |
| Unknown site | 25-30 Å | Exploratory |
| Protein-protein | 30-40 Å | Large interface |

### 4. Run Docking

#### AutoDock Vina

```bash
vina --receptor protein.pdbqt \
     --ligand ligand.pdbqt \
     --center_x 10.5 --center_y 20.3 --center_z 15.8 \
     --size_x 20 --size_y 20 --size_z 20 \
     --num_modes 10 \
     --exhaustiveness 8 \
     --out docked.pdbqt
```

#### SMINA (Vina derivative)

```bash
smina -r protein.pdbqt \
      -l ligand.pdbqt \
      --center_x 10.5 --center_y 20.3 --center_z 15.8 \
      --size_x 20 --size_y 20 --size_z 20 \
      --num_modes 10 \
      -o docked.sdf
```

#### GNINA (Deep learning scoring)

```bash
gnina -r protein.pdbqt \
      -l ligand.pdbqt \
      --center_x 10.5 --center_y 20.3 --center_z 15.8 \
      --size_x 20 --size_y 20 --size_z 20 \
      --seed 0 \
      -o docked.sdf
```

### 5. Analyze Results

#### Parse Docking Output

```python
from rdkit import Chem

# Read Vina output
suppl = Chem.SDMolSupplier('docked.sdf')
poses = [mol for mol in suppl]

# Get scores
for pose in poses:
    score = float(pose.GetProp('Score'))
    print(f"Affinity: {score} kcal/mol")
```

#### Analyze Interactions

```python
from plip import plif

# Get protein-ligand interactions
interactions = plif.get_interactions('protein.pdb', 'ligand.pdb')
```

#### Visualize

```python
# PyMOL
load protein.pdb
load docked.pdbqt
show surface
```

## Scoring Functions

### Vina Scoring

```
Score = ΔG = ΔG_gauss1 + ΔG_gauss2 + ΔG_repulsion + ΔG_hydrophobic + ΔG_hbond + ΔG_rotors
```

| Component | Description |
|-----------|-------------|
| gauss1 | Steric complementarity (attractive) |
| gauss2 | Steric complementarity (long-range) |
| repulsion | Steric clash penalty |
| hydrophobic | Hydrophobic interactions |
| hbond | Hydrogen bonding |
| rotors | Rotatable bond penalty |

### Typical Score Ranges

| Score Range | Interpretation |
|-------------|----------------|
| ≤ -10 | Excellent (rare) |
| -8 to -10 | Very good |
| -7 to -8 | Good |
| -6 to -7 | Moderate |
| -5 to -6 | Weak |
| > -5 | Poor |

### Ligand Efficiency Metrics

| Metric | Formula | Good Range |
|--------|---------|------------|
| LE | Score / Heavy Atoms | ≥ 0.3 kcal/mol/atom |
| LLE (LipE) | Score - LogP | ≥ 6 |
| FQ | Heavy Atoms / Score | ≤ 20 atoms/kcal/mol |

## Validation

### Cross-Docking

Redock known inhibitors to assess protocol accuracy.

**Success criteria**:
- RMSD ≤ 2.0 Å for top pose
- Correct binding mode reproduced
- Ranking consistent with activity

### Enrichment Factor

Measure ability to distinguish actives from decoys.

```
EF = (Hit_rate_top_x% / Hit_rate_total) × 100
```

**Good enrichment**: EF₁% > 30

## Best Practices

1. **Validate protocol**: Re-dock co-crystal ligand
2. **Check protonation states**: Histidine, acidic/basic groups
3. **Consider water**: Key bridging waters
4. **Generate multiple poses**: 10-20 modes
5. **Visual inspection**: Always check top poses
6. **Use consensus**: Combine multiple scoring functions
7. **Account for flexibility**: Ensemble docking if needed

## Common Pitfalls

| Pitfall | Solution |
|---------|----------|
| Wrong binding site | Validate with known ligand |
| Poor ligand conformations | Generate multiple conformers |
| Incorrect protonation | Check pKa, use correct tautomers |
| Ignoring water | Include key structural waters |
| Overfitting scoring | Use consensus scoring |
| Ignoring protein flexibility | Use multiple receptor conformations |

## Hardware Requirements

| Docking Engine | CPU | GPU | Memory |
|----------------|-----|-----|--------|
| Vina | Multi-core | No | 4 GB |
| SMINA | Multi-core | No | 4 GB |
| GNINA | Multi-core | Optional | 8 GB |
| DiffDock | - | Required | 16 GB |

## Benchmark Performance

| Engine | Speed (ligands/sec) | Accuracy (RMSD) |
|--------|---------------------|-----------------|
| Vina | 1-5 | 2-3 Å |
| SMINA | 2-10 | 2-3 Å |
| GNINA | 0.5-2 | 1-2 Å |
| DiffDock | 0.1-1 | 1-2 Å |

## Resources

- **AutoDock Vina**: http://vina.scripps.edu/
- **SMINA**: https://github.com/ccsb-scripps/AutoDock-Vina
- **GNINA**: https://github.com/gnina/gnina
- **Meeko**: https://github.com/forlilab/Meeko
- **PLIP**: https://plip-tool.biotec.tu-dresden.de/
