# Pipeline Analysis Methods Reference

Comprehensive reference for analyzing drug development pipelines.

## Overview

**Pipeline analysis** transforms raw trial and drug data into actionable competitive intelligence and strategic insights.

## Analytical Frameworks

### Temporal Analysis

#### Phase Progression Tracking

**Longitudinal tracking** of program movement:

```
Time series analysis:
- Entry into each phase
- Duration in each phase
- Phase transition probability
- Drop-out rates by phase
```

| Metric | Formula | Interpretation |
|--------|---------|----------------|
| Phase duration | End date - Start date | Typical development time |
| Transition rate | Programs advancing / Total | Success probability |
| Cumulative probability | Product of transitions | Overall success rate |
| Program velocity | Phase changes / Time | Development speed |

#### Growth Trend Analysis

**Year-over-year comparison**:

| Growth metric | Calculation | Benchmark |
|---------------|-------------|-----------|
| Absolute growth | Year N - Year N-1 | Program count change |
| Relative growth | (Year N - Year N-1) / Year N-1 | Percentage change |
| CAGR | (Final/Initial)^(1/n) - 1 | Multi-year average |

**Visualization options**:
- Line charts: Phase trends over time
- Stacked area: Composition changes
- Heatmaps: Therapeutic area evolution

### Competitive Analysis

#### Market Maturity Assessment

**Lifecycle stage analysis**:

| Stage | Characteristics | Strategy |
|-------|-----------------|----------|
| **Emerging** | <10 programs, Phase 1-2 only | First-in-class opportunity |
| **Growing** | 10-30 programs, Phase 1-3 | Fast follow or differentiation |
| **Mature** | 30-50 programs, multiple approvals | Niche focus or avoid |
| **Saturated** | 50+ programs, generics | Avoid or radical innovation |

#### Concentration Analysis

**Herfindahl-Hirschman Index (HHI)** for competition:

```
HHI = sum(squared market shares)

HHI < 1500: Unconcentrated (competitive)
HHI 1500-2500: Moderately concentrated
HHI > 2500: Highly concentrated (monopolistic)
```

**Applied to pipeline**:
- Company concentration by phase
- Mechanism concentration
- Geographic concentration

### Mechanism Analysis

#### Mechanism Classification

**Hierarchy of mechanisms**:

```
Level 1: Modality
├── Small molecule
├── Biologic
├── Cell therapy
├── Gene therapy
└── Other

Level 2: Mechanism class
├── Inhibitor
├── Activator
├── Modulator
├── Degrader
└── Bi-specific

Level 3: Specific mechanism
├── ATP-competitive
├── Allosteric
├── Covalent
└── Irreversible
```

#### Innovation Assessment

**Novelty scoring**:

| Novelty type | Score multiplier |
|--------------|------------------|
| First-in-class | 3.0 |
| First-in-generation | 2.0 |
| Best-in-class potential | 1.5 |
| Me-too | 1.0 |
| Generic | 0.5 |

**Innovation Index** = Sum(program × novelty) / Total programs

### Geographic Analysis

#### Regional Distribution

**Multi-region trial analysis**:

| Region | Phase 3 | Phase 2 | Phase 1 | Weight |
|--------|---------|---------|---------|--------|
| US | 45% | 38% | 42% | 3 |
| China | 30% | 35% | 38% | 2 |
| EU | 25% | 20% | 18% | 2 |
| Japan | 12% | 8% | 10% | 1 |
| Other | 8% | 5% | 5% | 0.5 |

**Regional exposure score** = sum(Weight × %)

#### Globalization Index

```
GI = 1 - (max_region_share - 1/N)
where N = number of regions

GI = 1: Perfectly distributed
GI = 0: Concentrated in one region
```

## Statistical Methods

### Survival Analysis

**Time-to-event analysis** for phase transitions:

| Method | Application |
|--------|-------------|
| Kaplan-Meier | Phase transition probability |
| Cox regression | Risk factors for success |
| Log-rank test | Compare groups |

**Output**: Median time in phase, survival curves

### Regression Analysis

**Predictive modeling**:

| Model | Use case | Features |
|-------|----------|----------|
| Logistic regression | Approval probability | Phase, mechanism, company |
| Poisson regression | Program count prediction | Time, therapeutic area |
| Time series | Trend forecasting | Historical counts |

### Network Analysis

**Collaboration networks**:

| Metric | Definition | Insight |
|--------|------------|--------|
| Degree | Number of partners | Collaboration breadth |
| Betweenness | Bridge importance | Influence |
| Clustering | Partner interconnection | Ecosystem density |

## Visualization Methods

### Pipeline Overviews

| Visualization | Use case | Tools |
|---------------|----------|-------|
| Funnel chart | Phase attrition | Excel, Tableau |
| Sankey diagram | Program flow | SankeyMATIC |
| Heatmap | Therapeutic area × Phase | R, Python |
| Bubble chart | Company × Phase × Count | Tableau, Plotly |

### Temporal Visualizations

| Visualization | Use case | Tools |
|---------------|----------|-------|
| Line chart | Phase trends | Excel, Plotly |
| Stacked area | Composition change | Plotly, ggplot2 |
| Streamgraph | Flow between categories | R, D3.js |
| Calendar heatmap | Trial start dates | Python, R |

### Competitive Visualizations

| Visualization | Use case | Tools |
|---------------|----------|-------|
| Treemap | Market share | Plotly, Tableau |
| Network graph | Company collaborations | Cytoscape, Gephi |
| Scatter plot | Innovation vs competition | R, Python |

## Reporting Templates

### Executive Summary Template

```markdown
# Pipeline Analysis: [Target/Indication] - [Year]

## Key Metrics

| Metric | Value | Change vs [Year-1] |
|--------|-------|-------------------|
| Total programs | [N] | [+/- X%] |
| Phase 3 programs | [N] | [+/- X%] |
| Active companies | [N] | [+/- X%] |
| Innovation index | [X.X] | [+/- X.X] |

## Market Maturity

**Current stage**: [Emerging/Growing/Mature/Saturated]

**Evidence**: [Supporting data]

## Key Trends

1. [Trend 1 with data]
2. [Trend 2 with data]
3. [Trend 3 with data]

## Strategic Implications

[Actionable insights]
```

### Detailed Analysis Template

```markdown
## By Phase

### Phase 3 ([N] programs)

| Drug | Company | Indication | Differentiation |
|------|---------|-----------|-----------------|
| [...] | [...] | [...] | [...] |

### Phase 2 ([N] programs)

[Similar table]

## By Company

### Top 10 Companies

| Rank | Company | Phase 3 | Phase 2 | Phase 1 | Total |
|------|---------|---------|---------|---------|-------|
| [...] | [...] | [...] | [...] | [...] | [...] |

## By Mechanism

| Mechanism | Count | Growth |
|-----------|-------|--------|
| [...] | [...] | [...] |

## Regional Distribution

| Region | Phase 3 | Phase 2 | Phase 1 |
|--------|---------|---------|---------|
| [...] | [...] | [...] | [...] |
```

## Data Processing

### Data Cleaning

| Issue | Detection | Resolution |
|-------|-----------|------------|
| Duplicate entries | Same drug, multiple sources | Merge with source attribution |
| Inconsistent phases | Phase notation varies | Standardize (1,2,3) |
| Company name variants | Subsidiaries, aliases | Standardize to parent |
| Stale data | Old trial dates | Cross-check, flag |

### Data Enrichment

| Enrichment | Source | Value |
|------------|--------|-------|
| Company classification | Internal database | Big pharma vs biotech |
| Mechanism mapping | Expert curation | Standardized MOA |
| Therapeutic area | MeSH terms | Consistent categories |
| Trial outcomes | Clinicaltrials.gov | Success/failure |

## Validation

### Quality Checks

1. **Completeness**: All required fields populated
2. **Accuracy**: Cross-reference with primary sources
3. **Consistency**: Logical phase progression
4. **Timeliness**: Data within acceptable age
5. **Uniqueness**: No duplicate entries

### Confidence Levels

| Level | Criteria |
|-------|----------|
| High | Multiple verified sources |
| Medium | Single reliable source |
| Low | Unverified or inferred |

## References

1. Wong CH, et al. *Biostatistics* 2019 - "Estimation of clinical trial success rates"
2. Hay M, et al. *Nat Biotechnol* 2014 - "Clinical development success rates"
3. DiMasi JA, et al. *J Health Econ* 2016 - "R&D costs for new drugs"
