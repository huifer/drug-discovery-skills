# Scaffold Analysis Reference

Comprehensive reference for scaffold analysis in drug discovery.

## Overview

**Scaffold analysis** identifies core structural frameworks to enable scaffold hopping, chemotype diversification, and IP analysis.

## Scaffold Definitions

### Murcko Scaffold

**Definition**: Core ring system plus linkers (R groups removed)

**Components**:
- Rings
- Ring连接者 (linkers between rings)
- Excludes: Substituents, terminal groups

**Example**:
```
Imatinib: CC1=C(C=C(C=C1)NC(=O)C2=CC(=C(C=C2)CN)N)Cl
Murcko scaffold: c1ccc(cc1)Nc2ncc(n2)C3CCN(CC3)c4ccc(cc4)F
```

**RDKit extraction**:
```python
from rdkit import Chem
from rdkit.Chem.Scaffolds import MurckoScaffold

mol = Chem.MolFromSmiles("CC1=CC=C(C=C1)CNC")
scaffold = MurckoScaffold.GetScaffoldForMol(mol)
scaffold_smiles = Chem.MolToSmiles(scaffold)
```

### Bemis-Murcko Scaffold

**Definition**: Rings + linkers + atom types (includes heteroatoms)

**Characterization**:
- Ring systems
- Framework bonds
- Side chain attachment points

**Classification**:
- Number of rings
- Number of frameworks
- Symmetry

### RECAP Scaffolds

**Definition**: Retrosynthetic combinatorial analysis procedure

**Bond types for cleavage**:
| RECAP type | Bond broken | Example |
|------------|-------------|---------|
| Amide | C(=O)-N | peptide bond |
| Ester | C(=O)-O | ester linkage |
| Amine | C-N | tertiary amine |
| Urea | N-C(=O)-N | urea bond |
| Ether | C-O-C | ether linkage |
| Olefin | C=C | double bond |
| Aromatic | C-C(aromatic) | aryl-aryl |
| Quaternary | C-C(quaternary) | center |

**Use cases**:
- Fragment-based design
- Retrosynthetic analysis
- Library design

### Graph Scaffold

**Definition**: Topological structure only (no atom types)

**Properties**:
- Connectivity only
- Ignores element types
- Very abstract

**Use cases**:
- Very broad scaffold hopping
- Novel scaffold identification

## Scaffold Hopping Strategies

### Ring Replacement

**Bioisosteric substitution**:

| Original | Replacement | Rationale |
|----------|-------------|-----------|
| Benzene | Pyridine | Add H-bond acceptor |
| Benzene | Thiophene | Slightly larger, polarizable |
| Phenyl | Cyclohexyl | Remove aromaticity |
| Pyridine | Pyrimidine | Add H-bond acceptor |
| Indole | Benzimidazole | Move nitrogen |
| Pyrrole | Imidazole | Add nitrogen |

**Considerations**:
- Similar size and shape
- Electronic properties
- Synthetic accessibility
- Novelty (IP position)

### Ring Opening/Closing

**Topological modifications**:

| Transformation | Example | Effect |
|----------------|---------|--------|
| Ring opening | Cyclohexane → hexane chain | More flexibility |
| Ring closing | Chain → cyclized | Constrain |
| Ring expansion | 5-membered → 6-membered | Reduce angle strain |
| Ring contraction | 6-membered → 5-membered | Increase strain |

### Linker Modification

**Connectivity changes**:

| Original | Modified | Effect |
|----------|----------|--------|
| -CH2- | -NH- | Add H-bond donor |
| -CH2- | -O- | Add H-bond acceptor |
| -CH2-CH2- | -C≡C- | Rigidify |
| Flexible | Amide | Rigidify + H-bond |

### Heteroatom Swap

**Element replacement**:

| Original | Replacement | Effect |
|----------|-------------|--------|
| N → O | Similar size, less basic | |
| O → S | Larger, polarizable | |
| C → N | Add H-bond site | |
| N → C | Remove basicity | |

## Scaffold Analysis Methods

### Scaffold Extraction

**RDKit implementation**:
```python
from rdkit import Chem
from rdkit.Chem.Scaffolds import MurckoScaffold
from rdkit.Chem import AllChem

# Get Murcko scaffold
mol = Chem.MolFromSmiles(smiles)
scaffold = MurckoScaffold.GetScaffoldForMol(mol)
scaffold_smiles = Chem.MolToSmiles(scaffold)

# Get scaffold framework
framework = MurckoScaffold.MakeScaffoldGeneric(scaffold)
framework_smiles = Chem.MolToSmiles(framework)

# Number of rings
num_rings = mol.GetRingInfo().NumRings()
```

### Scaffold Similarity

**Tanimoto on scaffolds**:
```python
# Compare scaffolds
from rdkit import DataStructs
from rdkit.Chem import AllChem

fp1 = AllChem.GetMorganFingerprintAsBitVect(scaffold1, 2)
fp2 = AllChem.GetMorganFingerprintAsBitVect(scaffold2, 2)
similarity = DataStructs.TanimotoSimilarity(fp1, fp2)
```

**Scaffold families**:
- Same scaffold: Tanimoto = 1.0
- Similar scaffold: Tanimoto > 0.7
- Related scaffold: Tanimoto > 0.5
- Different: Tanimoto < 0.5

### Scaffold Diversity

**Metrics**:

| Metric | Definition | Use |
|--------|------------|-----|
| Scaffold count | Number of unique scaffolds | Library diversity |
| Scaffold frequency | Compounds per scaffold | Popularity |
| Gini coefficient | Scaffold distribution skew | Concentration |
| Shannon entropy | Diversity of distribution | Evenness |

**Interpretation**:
| Gini coefficient | Distribution |
|------------------|-------------|
| 0-0.3 | Even (diverse) |
| 0.3-0.6 | Moderately concentrated |
| 0.6-1.0 | Highly concentrated |

## Scaffold Hopping Workflow

### Systematic Approach

```
1. Define query scaffold
   ├─ Extract Murcko scaffold
   └─ Identify key features

2. Search for similar scaffolds
   ├─ Database mining (ChEMBL, PubChem)
   └─ Virtual enumeration

3. Filter candidates
   ├─ Property matching
   ├─ Bioisosteric rules
   └─ Synthetic accessibility

4. Rank candidates
   ├─ Scaffold similarity
   ├─ Property similarity
   └─ Novelty score

5. Select and validate
   ├─ Computational assessment
   ├─ Synthetic planning
   └─ Experimental testing
```

### Virtual Scaffold Enumeration

**Rules-based generation**:
```python
# Example: bioisosteric replacements
replacements = {
    'c1ccccc1': ['c1ccccn1', 'c1cccsc1', 'C1CCCCC1'],
    'c1ccccn1': ['c1ccncn1', 'c1cccnc1'],
    'C1CCCCC1': ['c1ccccc1', 'C1CCCNC1'],
}
```

**Software tools**:
- Schrodinger's Scaffold Hopper
- OpenEye's Ogham
- RDKit's MurckoScaffold
- BioSter database

## Scaffold Classification

### Ring System Categories

| Category | Rings | Example |
|----------|-------|---------|
| **Monocyclic** | 1 | Benzene, pyridine |
| **Bicyclic** | 2 | Naphthalene, indole |
| **Tricyclic** | 3 | Anthracene, carbazole |
| **Polycyclic** | 4+ | Steroids |

### Bridged vs Fused

| Type | Description | Example |
|------|-------------|---------|
| **Fused** | Shared bond | Naphthalene |
| **Bridged** | Shared atoms | Quinidine |
| **Spiro** | Shared atom | Spiro compounds |

### Heterocycle Classification

**By element**:
| Type | Contains | Example |
|------|----------|---------|
| Carbocycle | Carbon only | Benzene |
| Heterocycle | Non-carbon | Pyridine (N), thiophene (S) |

**By saturation**:
| Type | Bonding | Example |
|------|---------|---------|
| Aromatic | Delocalized | Pyridine |
| Saturated | Single bonds | Piperidine |
| Partial | Mixed | Dihydropyridine |

## Scaffold Frequency Analysis

### ChEMBL Scaffold Frequency

| Scaffold | Count | Use |
|----------|-------|-----|
| Benzene | >500,000 | Universal |
| Pyridine | >100,000 | Very common |
| Piperidine | >50,000 | Common |
| Indole | >30,000 | Drug-like |
| Quinazoline | >10,000 | Kinase inhibitors |
| Pyrrolopyrimidine | >5,000 | Selective kinases |
| Imidazopyridazine | <1,000 | Niche |

### Interpretation

| Frequency | Strategy |
|-----------|----------|
| Very high (>50k) | Crowded, novelty low |
| High (10-50k) | Popular, moderate novelty |
| Medium (5-10k) | Reasonable novelty |
| Low (<5k) | Good novelty opportunity |
| Very low (<1k) | High novelty, higher risk |

## Data Sources

| Database | URL | Coverage |
|----------|-----|----------|
| ChEMBL | ebi.ac.uk/chembl | Bioactive compounds |
| PubChem | pubchem.ncbi.nlm.nih.gov | Large dataset |
| ZINC | zinc.docking.org | Purchasable compounds |
| BindingDB | bindingdb.org | Binding data |
| DrugBank | drugbank.com | Approved drugs |

## References

1. Bemis GW, Murcko MA. *J Med Chem* 1996 - "The properties of known drugs"
2. Lewell XQ, et al. *J Med Chem* 1998 - "RECAP retrosynthetic combinatorial analysis"
3. Schuffenhauer A, et al. *J Chem Inf Comput Sci* 2003 - "Scaffold hierarchy"
4. Wetzel S, et al. *Nat Chem Biol* 2009 - "Scaffolds in drug discovery"
