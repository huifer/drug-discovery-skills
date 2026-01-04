# Market Sizing Methodology

Comprehensive guide for pharmaceutical market sizing and forecasting.

## Overview

Market sizing in pharma requires combining epidemiology, pricing, and competitive dynamics.

**Key equation**:
```
Market Size = Addressable Population × Price × Penetration
```

## Patient Funnel Methodology

### The Funnel

```
Incidence (new cases per year)
     ↓ (× Diagnosis Rate)
Diagnosed Population
     ↓ (× Biomarker Testing Rate)
Tested Population
     ↓ (× Biomarker Positive Rate)
Biomarker Positive Population
     ↓ (× Treatment Eligibility Rate)
Treatment-Eligible Population
     ↓ (× Treatment Access Rate)
Addressable Market
```

### Conversion Rates (Typical Ranges)

| Stage | Typical Range | Data Source |
|-------|---------------|-------------|
| Diagnosis | 60-85% | GBD, registries |
| Biomarker testing | 40-80% | Real-world data |
| Biomarker positive | varies by target | Literature |
| Treatment eligible | 60-80% | Label, guidelines |
| Treatment access | 40-80% | Reimbursement, guidelines |

### Example: EGFR+ NSCLC (China)

| Stage | Population | Rate | Result |
|-------|------------|------|--------|
| Incidence | 850,000 | - | 850,000 |
| Diagnosed | - | 80% | 680,000 |
| Tested | - | 70% | 476,000 |
| EGFR+ | - | 40% (Asia) | 190,000 |
| Treatment eligible | - | 75% | 143,000 |
| Access | - | 65% | 93,000 |

**Addressable market**: 93,000 patients

## Market Sizing Approaches

### Top-Down (Epidemiology-Driven)

1. Start with epidemiology (GBD, registries)
2. Apply patient funnel
3. Apply pricing assumptions
4. Apply competition/market share

**Best for**: New markets, rare diseases

### Bottom-Up (Prescription-Driven)

1. Start with prescription data
2. Extrapolate to universe
3. Adjust for future trends

**Best for**: Established markets, competitive landscapes

### Hybrid

Combine both approaches and triangulate.

**Best for**: Validation, cross-checking

## Pricing Methodology

### Price Benchmarks

| Country | Relative Price | Source |
|---------|----------------|--------|
| United States | 100% | WAC, ASP |
| Germany | 65-75% | AMNOG |
| France | 55-65% | HAS |
| UK | 50-60% | NICE |
| Japan | 55-65% | Chuikyo |
| China | 30-40% | NRDL |
| Canada | 65-75% | CADTH/pCODR |
| Australia | 55-65% | PBAC |

### Pricing Factors

1. **Clinical value** - Survival benefit, response rate
2. **Competitive landscape** - Number of alternatives
3. **Payer environment** - HTA requirements
4. **Disease burden** - Unmet need
5. **Budget impact** - Total population affected

### Price Trend Assumptions

| Year | Price Erosion | Drivers |
|------|---------------|----------|
| Launch | 0% | Full price |
| Year 1 | 0-2% | Limited |
| Year 2 | 2-5% | Discounts |
| Year 3-5 | 3-8% | Competition, HTA |
| Year 5+ | 5-15% | Generics, biosimilars |

## Competitive Landscape Analysis

### Market Share Evolution

```
Year 1 (Launch): 5-15% share
Year 2: 10-25%
Year 3: 15-30%
Year 4: 20-35%
Year 5: 25-40% (plateau)
```

### Generic/Biosimilar Impact

| Year Post-Loss | Generic Share | Price Impact |
|----------------|---------------|--------------|
| Year 1 | 10-30% | -20% |
| Year 2 | 40-60% | -50% |
| Year 3 | 70-90% | -80% |

## Forecasting Models

### Trend-Based Forecast

```
Market(t) = Market(t-1) × (1 + Growth Rate)
```

**Use**: Stable markets with established trends

### Epidemiology-Driven Forecast

```
Market(t) = Incidence(t) × Funnel(t) × Price(t) × Share(t)
```

**Use**: New entrants, changing epidemiology

### Scenario Analysis

| Scenario | Assumptions | Use Case |
|----------|-------------|----------|
| Base | Most likely | Primary forecast |
| Bull | Optimistic | Upside potential |
| Bear | Pessimistic | Downside risk |

### Key Forecast Inputs

| Input | Source | Uncertainty |
|-------|--------|-------------|
| Incidence trend | GBD forecast | Low-medium |
| Diagnosis rate | Registries | Medium |
| Testing rate | Real-world data | High |
| Pricing | HTA outcomes | High |
| Competition | Pipeline analysis | High |
| Access | Reimbursement | Medium-high |

## Geographic Segmentation

### Market Tiering

| Tier | Countries | Characteristics |
|------|-----------|----------------|
| Tier 1 | US, EU5, Japan | High price, established access |
| Tier 2 | Canada, Australia, Brazil | Medium price, developing access |
| Tier 3 | China, India, Russia | Low price, growing access |
| Tier 4 | Rest of World | Variable price, limited access |

### Regional Weights (Oncology, Example)

| Region | Market Share |
|--------|--------------|
| United States | 40-45% |
| EU5 | 20-25% |
| Japan | 8-12% |
| China | 10-15% |
| Rest of World | 15-20% |

## Validation and Calibration

### Cross-Check Methods

| Method | Source | Use Case |
|--------|--------|----------|
| Compare to analyst reports | Equity research | Reasonableness check |
| Compare to competitors | Public financials | Market validation |
| Prescription audit | IQVIA, Symphony | Volume validation |
| Expert interviews | KOLs | Assumption validation |

### Common Biases

| Bias | Description | Mitigation |
|-------|-------------|------------|
| Optimism bias | Overestimating share | Use conservative assumptions |
| Base rate neglect | Ignoring historical norms | Benchmark to similar launches |
| Anchoring | Over-reliance on one data point | Triangulate sources |
| Confirmation bias | Seeking confirming data | Challenge assumptions |

## Sensitivity Analysis

### Key Sensitivities

| Parameter | Low | Base | High | Impact |
|-----------|-----|------|------|--------|
| Incidence | -20% | Base | +20% | High |
| Testing rate | -10% | Base | +10% | Medium-high |
| Price | -20% | Base | +20% | High |
| Market share | -5% | Base | +5% | Medium |
| Access | -10% | Base | +10% | Medium-high |

### Tornado Diagram

Rank sensitivities by impact on market size.

## Presentation and Reporting

### Market Sizing Report Structure

1. **Executive Summary**
   - Key assumptions
   - Market size (base year)
   - Forecast growth
   - Key opportunities/risks

2. **Epidemiology**
   - Incidence/prevalence
   - Patient funnel
   - Regional breakdown

3. **Market Sizing**
   - Current market
   - Forecast by year
   - Regional markets

4. **Pricing**
   - Price benchmarks
   - Price trend assumptions
   - HTA considerations

5. **Competition**
   - Current market
   - Pipeline threats
   - Generic impact

6. **Opportunities**
   - Untested regions
   - New indications
   - Combination therapies

7. **Risks**
   - Pricing pressure
   - Competition
   - Access barriers

8. **Sensitivity Analysis**
   - Key sensitivities
   - Scenario analysis

### Visualizations

| Chart Type | Use Case |
|------------|----------|
| Funnel diagram | Patient flow |
| Bar chart | Regional comparison |
| Line chart | Market trend |
| Pie chart | Market share |
| Waterfall | Bridge from incidence to market |
| Tornado | Sensitivity analysis |

## Best Practices

1. **Document assumptions** - All rates, sources, dates
2. **Use multiple sources** - Triangulate key numbers
3. **Update regularly** - Epidemiology, pricing, competition change
4. **Validate externally** - Compare to analyst reports, expert opinion
5. **Show uncertainty** - Use scenarios, sensitivity analysis
6. **Focus on drivers** - What changes the answer?
7. **Be conservative** - It's better to underpromise

## Common Pitfalls

| Pitfall | Description | Solution |
|---------|-------------|----------|
| Incidence vs prevalence | Confusing stock vs flow | Be explicit about timing |
| Ignoring testing | Assuming all patients tested | Use real-world testing rates |
| Static pricing | Prices decline over time | Model price erosion |
| Ignoring generics | No generic competition | Model generic entry |
| Overestimating access | Not everyone gets treated | Use access rates |
| Single point estimate | No uncertainty | Use scenarios |

## Resources

### Data Sources

- **Epidemiology**: GBD, WHO, SEER, cancer registries
- **Pricing**: WAC, ASP, HTA websites
- **Competition**: Public filings, analyst reports
- **Prescriptions**: IQVIA, Symphony, similar

### Tools

- **Epidemiology**: IHME GBD Compare
- **Pricing**: SSR Health, Red Book
- **Market research**: Evaluate, Datamonitor

### Publications

- **ASCO abstracts**: Trial data
- **NCCN guidelines**: Treatment patterns
- **ESMO presentations**: European data
