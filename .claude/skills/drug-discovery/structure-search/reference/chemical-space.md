# Chemical Space Analysis Reference

Comprehensive reference for chemical space analysis and visualization.

## Overview

**Chemical space** is the multi-dimensional space spanned by molecular descriptors, where each compound is represented as a point.

## Dimensionality Reduction

### Principal Component Analysis (PCA)

**Linear dimensionality reduction**:

| Aspect | Description |
|--------|-------------|
| Goal | Maximize variance explained |
| Output | Orthogonal components |
| Interpretation | Components are linear combinations |

**Usage**:
```python
from sklearn.decomposition import PCA

pca = PCA(n_components=2)
coords = pca.fit_transform(descriptor_matrix)
```

**Pros**:
- Fast
- Deterministic
- Interpretable loadings

**Cons**:
- Linear only
- May miss non-linear structure

### t-SNE

**t-Distributed Stochastic Neighbor Embedding**:

| Aspect | Description |
|--------|-------------|
| Goal | Preserve local structure |
| Output | 2D/3D embedding |
| Parameters | perplexity, learning rate |

**Usage**:
```python
from sklearn.manifold import TSNE

tsne = TSNE(n_components=2, perplexity=30)
coords = tsne.fit_transform(descriptor_matrix)
```

**Pros**:
- Excellent for visualization
- Preserves local clusters
- Non-linear

**Cons**:
- Slow for large datasets
- Stochastic (different each run)
- Perplexity sensitive

### UMAP

**Uniform Manifold Approximation and Projection**:

| Aspect | Description |
|--------|-------------|
| Goal | Preserve global and local structure |
| Output | 2D/3D embedding |
| Parameters | n_neighbors, min_dist |

**Usage**:
```python
import umap

reducer = umap.UMAP(n_neighbors=15, min_dist=0.1)
coords = reducer.fit_transform(descriptor_matrix)
```

**Pros**:
- Fast (even for large datasets)
- Preserves global structure
- Deterministic (same seed)

**Cons**:
- Newer method (less established)
- Parameter sensitive

## Molecular Descriptors

### Physicochemical Descriptors

**Commonly used for chemical space mapping**:

| Descriptor | Description | Range | Relevance |
|------------|-------------|-------|-----------|
| **MW** | Molecular weight | 100-500 | Drug-likeness |
| **LogP** | Lipophilicity | -2 to 8 | Permeability |
| **HBD** | H-bond donors | 0-10 | Solubility |
| **HBA** | H-bond acceptors | 0-20 | Solubility |
| **PSA** | Polar surface area | 0-200 | Permeability |
| **RotBonds** | Rotatable bonds | 0-20 | Flexibility |
| **Rings** | Ring count | 0-10 | Rigidity |
| **Fsp3** | sp3 carbon fraction | 0-1 | 3D character |

### Rule-Based Filters

**Drug-likeness rules**:

| Rule | Criteria | Pass threshold |
|------|----------|----------------|
| **Lipinski** | MW ≤ 500, LogP ≤ 5, HBD ≤ 5, HBA ≤ 10 | ≤ 1 violation |
| **Veber** | RotBonds ≤ 10, PSA ≤ 140 | Both |
| **Bickerton** | QED score | > 0.5 |
| **Egan** | LogP ≤ 5.88, PSA ≤ 131.6 | Both |

**Emerging properties**:
| Property | Target | Rationale |
|----------|--------|-----------|
| **Fsp3** | > 0.4 | More 3D character |
| **Chiral centers** | ≥ 1 | Better specificity |
| **Aromatic ring count** | ≤ 3 | Reduce attrition |

### Fingerprints as Descriptors

**Using fingerprints for chemical space**:

| Fingerprint | Use case | Dimensionality |
|-------------|----------|----------------|
| Morgan | General purpose | 2048 |
| MACCS | Fast mapping | 166 |
| RDKit | Structural features | 2048 |

**Dimensionality reduction recommended**:
- PCA: Fast, linear
- t-SNE: Best visualization
- UMAP: Balanced approach

## Clustering Methods

### Hierarchical Clustering

**Agglomerative clustering**:

| Linkage | Description | Use case |
|---------|-------------|----------|
| **Ward** | Minimize variance | Compact clusters |
| **Average** | Average distance | Balanced |
| **Complete** | Maximum distance | Compact clusters |
| **Single** | Minimum distance | Chain-like |

**Dendrogram** interpretation:
- Height = dissimilarity at merge
- Cut level determines cluster count

### K-Means Clustering

**Partition-based clustering**:

| Parameter | Effect |
|-----------|--------|
| K (clusters) | Fewer = broader, more = specific |
| Initialization | Random vs k-means++ |
| Max iterations | Convergence |

**Use cases**:
- Large datasets
- Predefined cluster count
- Fast clustering

### Density-Based Clustering

**DBSCAN algorithm**:

| Parameter | Effect |
|-----------|--------|
| epsilon | Neighborhood radius |
| min_samples | Minimum points for cluster |

**Pros**:
- Finds arbitrary shapes
- Identifies outliers
- No predefined K

**Cons**:
- Parameter sensitive
- Struggles with varying density

### Butina Clustering

**Leader-follower algorithm**:

**Steps**:
1. Calculate similarity matrix
2. Pick cluster leader (most neighbors)
3. Assign neighbors to cluster
4. Repeat with remaining compounds

**Parameters**:
- Cutoff: Minimum similarity for clustering

## Diversity Analysis

### Diversity Metrics

| Metric | Formula | Interpretation |
|--------|---------|----------------|
| **Scaffold diversity** | Unique scaffolds / Total | 1 = all different |
| **Gini coefficient** | Inequality measure | 0 = equal, 1 = skewed |
| **Shannon entropy** | -Σp·log(p) | Higher = more diverse |
| **Average pairwise Tanimoto** | Mean similarity | Lower = more diverse |

### MaxMin Picking

**Select diverse subset**:

**Algorithm**:
1. Pick random starting point
2. Find point furthest from selected
3. Add to selection
4. Repeat until subset size reached

**Use cases**:
- Library subset selection
- Representative panel
- Screening set design

## Chemical Space Visualization

### Scatter Plots

**2D coordinate plots**:

| Axes | Description |
|------|-------------|
| PCA 1 vs PCA 2 | Principal components |
| t-SNE 1 vs t-SNE 2 | Non-linear embedding |
| UMAP 1 vs UMAP 2 | Manifold projection |
| MW vs LogP | Property space |

**Enhancements**:
- Color by: Scaffold, activity, properties
- Size by: Potency, frequency
- Shape by: Class, source

### Property Heatmaps

**2D property grids**:

| Property X | Property Y | Interpretation |
|------------|------------|----------------|
| MW | LogP | Lipophilicity vs size |
| HBD | HBA | Hydrogen bonding |
| PSA | LogP | Permeability space |

### Network Graphs

**Similarity networks**:

| Element | Meaning |
|---------|---------|
| Node | Compound |
| Edge | Similarity above threshold |
| Color | Scaffold or property |
| Size | Importance or frequency |

## Reference Sets

### Drug-like Space

**Reference collections**:

| Set | Source | Size | Characteristics |
|-----|--------|------|------------------|
| **Approved drugs** | DrugBank | ~2,500 | Oral drugs |
| **Clinical candidates** | ChEMBL | ~10,000 | Phase 1-3 |
| **PAINS** | Filter | ~480 | Problematic substructures |
| **Aggregators** | Filter | ~200 | Colloidal formers |

### Property Distributions

**Typical ranges for oral drugs**:

| Property | Median | 5th-95th percentile |
|----------|--------|---------------------|
| MW | 350 | 200-550 |
| LogP | 3.0 | -1 to 7 |
| HBD | 1 | 0-4 |
| HBA | 4 | 1-9 |
| PSA | 80 | 20-150 |
| RotBonds | 5 | 0-12 |

## Software Tools

| Tool | Language | Features |
|------|----------|----------|
| **RDKit** | Python | Descriptors, fingerprints |
| **scikit-learn** | Python | PCA, clustering, t-SNE |
| **umap-learn** | Python | UMAP embedding |
| **Canvas** | Commercial | Chemical space analysis |
| **MOE** | Commercial | Integrated drug design |
| **Schrödinger** | Commercial | Pipeline pilot |

## Best Practices

1. **Standardize compounds** before analysis
   - Same protonation state
   - Canonical tautomers
   - Remove salts

2. **Use multiple visualization methods**
   - PCA: Quick overview
   - t-SNE: Detailed clusters
   - UMAP: Balanced view

3. **Color meaningfully**
   - Activity: SAR interpretation
   - Scaffold: Chemical families
   - Source: Data provenance

4. **Report parameters**
   - Random seed (for reproducibility)
   - Descriptor set
   - Algorithm settings

## References

1. O'Boyle NM, et al. *J Cheminf* 2011 - "RDKit: Open-source cheminformatics"
2. Van der Maaten L, Hinton G. *JMLR* 2008 - "Visualizing data using t-SNE"
3. McInnes L, et al. *JOSS* 2018 - "UMAP: Uniform Manifold Approximation"
4. Maggiora GM. *J Chem Inf Model* 2022 - "Molecular similarity and chemical space"
