# Molecular Fingerprint Reference

Comprehensive reference for molecular fingerprints in similarity searching.

## Overview

**Molecular fingerprints** encode molecular structure as bit vectors or count vectors for similarity searching and clustering.

## Fingerprint Types

### Hashed Fingerprints

| Fingerprint | Length | Best use | Speed |
|-------------|--------|----------|-------|
| **Morgan (ECFP)** | 2048 | General purpose | Fast |
| **RDKit** | 2048 | Structural features | Fast |
| **Atom Pair** | 2048 | Substructure | Medium |
| **Topological Torsion** | 2048 | Conformations | Medium |
| **Avalon** | 512/1024 | Scaffold search | Very fast |

### Keyed Fingerprints

| Fingerprint | Length | Best use |
|-------------|--------|----------|
| **MACCS** | 166 | Drug-likeness |
| **PubChem** | 881 | PubChem search |
| **ChemAxon** | 1024 | Chemical features |
| **MRC (Multi-level)** | Variable | Multi-resolution |

## Detailed Fingerprint Descriptions

### Morgan Fingerprints (ECFP/FCFP)

**Extended Connectivity Fingerprints** - circular atom environments:

| Parameter | Values | Default | Effect |
|-----------|--------|---------|--------|
| Radius | 0-3 | 2 | Larger = broader environment |
| NBits | 64-4096 | 2048 | Larger = less collisions |
| Invariants | ECFP, FCFP | ECFP | E=ecfp, F=fcfp |
| UseCounts | True/False | False | Counts vs bits |

**RDKit usage**:
```python
from rdkit import Chem
from rdkit.Chem import AllChem

mol = Chem.MolFromSmiles("CC1=CC=C(C=C1)CNC")
fp = AllChem.GetMorganFingerprintAsBitVect(mol, radius=2, nBits=2048)
```

**Pros**:
- Captures local environment
- Rotation-invariant
- Widely adopted

**Cons**:
- No stereochemistry by default
- May miss global features

### MACCS Keys

**166 predefined structural keys**:

**Key categories**:
- Aromatic rings
- Heteroatoms
- Functional groups
- Bond types
- Substructures

**RDKit usage**:
```python
from rdkit import Chem
from rdkit.Chem import MACCSkeys

mol = Chem.MolFromSmiles("CC1=CC=C(C=C1)CNC")
fp = MACCSkeys.GenMACCSKeys(mol)
```

**Pros**:
- Fast (fixed length)
- Interpretable bits
- Good for drug-likeness

**Cons**:
- Fixed substructures only
- Limited to 166 features

### RDKit Fingerprint

**Daylight-like fingerprint**:

**Parameters**:
| Parameter | Default | Effect |
|-----------|---------|--------|
| minPath | 1 | Minimum path length |
| maxPath | 7 | Maximum path length |
| fpSize | 2048 | Fingerprint size |
| nBitsPerHash | 2 | Bits per pattern |

**RDKit usage**:
```python
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors

mol = Chem.MolFromSmiles("CC1=CC=C(C=C1)CNC")
fp = Chem.RDKFingerprint(mol)
```

**Pros**:
- Captures paths
- Interpretable
- Good for scaffold search

**Cons**:
- Path-based only
- May miss ring features

### Atom Pair Fingerprint

**Pairs of atoms and their distances**:

**RDKit usage**:
```python
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors

mol = Chem.MolFromSmiles("CC1=CC=C(C=C1)CNC")
fp = rdMolDescriptors.GetHashedAtomPairFingerprintAsBitVect(mol)
```

**Pros**:
- Distance information
- Good for scaffold search

**Cons**:
- Slower computation
- Less interpretable

### Topological Torsion Fingerprint

**Sequences of 4 bonded atoms**:

**RDKit usage**:
```python
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors

mol = Chem.MolFromSmiles("CC1=CC=C(C=C1)CNC")
fp = rdMolDescriptors.GetHashedTopologicalTorsionFingerprintAsBitVect(mol)
```

**Pros**:
- Captures torsion info
- Good for conformer search

**Cons**:
- Computationally intensive
- Higher dimensionality

## Similarity Coefficients

### Tanimoto Coefficient

**Most commonly used** for binary fingerprints:

```
T(A,B) = |A ∩ B| / |A ∪ B|
        = c / (a + b - c)
```

Where:
- a = bits set in A
- b = bits set in B
- c = bits set in both

**Range**: 0-1 (0 = no similarity, 1 = identical)

**Use cases**:
- General similarity searching
- Scaffold comparison
- Clustering

### Dice Coefficient

**Alternative to Tanimoto**:

```
D(A,B) = 2|A ∩ B| / (|A| + |B|)
       = 2c / (a + b)
```

**Properties**:
- Same range (0-1)
- Higher than Tanimoto for same pair
- More weight to common bits

### Cosine Coefficient

**Vector-based similarity**:

```
C(A,B) = (A · B) / (||A|| × ||B||)
```

**Use cases**:
- Count vectors
- Feature-weighted fingerprints

### Tversky Index

**Asymmetric similarity**:

```
T(A,B) = |A ∩ B| / (α|A\B| + β|B\A| + |A ∩ B|)
```

**Parameters**:
- α = weight for unique bits in A
- β = weight for unique bits in B
- α = β = 1: Tanimoto
- α = β = 0.5: Dice

**Use cases**:
- Substructure search (α=0, β=1)
- Superstructure search (α=1, β=0)

## Similarity Thresholds

### Interpretation Guide

| Tanimoto | Interpretation | Use case |
|----------|----------------|----------|
| 1.0 | Identical | Duplicate detection |
| 0.9-1.0 | Same analog series | SAR analysis |
| 0.7-0.9 | Same scaffold | Lead hopping |
| 0.5-0.7 | Similar structure | General search |
| 0.3-0.5 | Some similarity | Broad search |
| <0.3 | Different chemotypes | Dissimilar |

### Threshold Selection

**By application**:

| Application | Threshold | Rationale |
|-------------|-----------|-----------|
| Duplicate detection | >0.95 | High precision |
| Analog search | >0.85 | Same series |
| Scaffold search | >0.7 | Related scaffolds |
| Broad search | >0.5 | Similar properties |
| Very broad | >0.3 | Any similarity |

## Fingerprint Selection Guide

### Decision Tree

```
Need interpretable bits?
├─ Yes → MACCS keys
└─ No
   ├─ Need speed?
   │  ├─ Yes → Avalon (512) or RDKit
   │  └─ No → Morgan (ECFP4)
   ├─ Need substructure?
   │  └─ Atom pair
   ├─ Need conformations?
   │  └─ Topological torsion
   └─ General purpose
      └─ Morgan (ECFP4, radius=2, 2048 bits)
```

### Performance Comparison

| Fingerprint | Generation | Search | Memory |
|-------------|-------------|--------|--------|
| MACCS | Very fast | Very fast | Low |
| Morgan | Fast | Fast | Medium |
| RDKit | Fast | Fast | Medium |
| Atom pair | Medium | Medium | Medium |
| Top torsion | Slow | Medium | High |

## Best Practices

1. **Standardize molecules** before fingerprinting
   - Neutralize charges
   - Remove salts
   - Canonical tautomers
   - Aromaticity perception

2. **Use appropriate radius** for Morgan
   - Radius 1 (ECFP2): Immediate environment
   - Radius 2 (ECFP4): Default choice
   - Radius 3 (ECFP6): Broader context

3. **Consider fingerprint length**
   - 512 bits: Fast, some collisions
   - 1024 bits: Balanced
   - 2048 bits: Standard, low collisions
   - 4096 bits: Large databases

4. **Multiple fingerprints** for comprehensive search
   - Morgan for general similarity
   - MACCS for drug-likeness
   - Atom pair for substructure

## References

1. Rogers D, Hahn M. *J Chem Inf Model* 2010 - "Extended-connectivity fingerprints"
2. Morgan HL. *J Chem Doc* 1965 - "The generation of a unique machine description"
3. Willett P. *J Chem Inf Comput Sci* 1998 - "Chemical similarity searching"
4. Maggiora GM. *J Chem Inf Model* 2022 - "The ups and downs of molecular similarity"
