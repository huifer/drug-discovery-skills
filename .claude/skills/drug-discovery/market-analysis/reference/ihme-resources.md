# IHME Resources Reference

Institute for Health Metrics and Evaluation resources for epidemiology and forecasting.

## Overview

**Institution**: Institute for Health Metrics and Evaluation (IHME)
**Affiliation**: University of Washington
**Mission**: Provide rigorous, comparable measurement of world's health problems

**Website**: https://www.healthdata.org/

## Key Datasets

### Global Burden of Disease (GBD)

**Description**: Comprehensive assessment of health loss from diseases, injuries, and risk factors

**Coverage**: 204 countries and territories, 369 diseases and injuries

**Time period**: 1990-present (updated annually)

**Access**: http://ghdx.healthdata.org/gbd-2019/

**Data includes**:
- Mortality
- Morbidity
- Prevalence
- Incidence
- DALYs
- Life expectancy
- Risk factor attribution

### Global Health Expenditure Database (GHED)

**Description**: Health spending data globally

**Coverage**: 190+ countries

**Access**: https://www.who.int/health-financing/gheed/en/

**Data includes**:
- Total health expenditure
- Government health expenditure
- Out-of-pocket spending
- External health aid

### Disease Forecasting

**Description**: IHME's forecasting models for future burden

**URL**: https://www.healthdata.org/forecasting

**Forecast horizon**: To 2040 and 2050

**Models**:
- Socio-demographic index (SDI) forecasting
- Risk factor trends
- Disease-specific models

## IHME Data Visualization Tools

### GBD Compare

**URL**: https://vizhub.healthdata.org/gbd-compare

**Features**:
- Single country exploration
- Cause comparisons
- Time trends
- Risk factor decomposition
- Data download

**Use cases**:
- Country-specific epidemiology
- Comparative analysis
- Presentation graphics

### GBD Heat Map

**URL**: https://vizhub.healthdata.org/gbd-heatmap

**Features**:
- World map choropleth
- Cause-specific heat maps
- Time animation
- Country ranking

**Use cases**:
- Geographic patterns
- Visual presentations
- Country prioritization

### GBD Arrow Diagram

**URL**: https://vizhub.healthdata.org/gbd-arrow-diagram

**Features**:
- Decomposition of health changes
- Driver attribution (population, age, rates, epidemiology)
- Time period comparison

**Use cases**:
- Understanding drivers of change
- Scenario planning

### GBD Cohort Visualization

**URL**: https://vizhub.healthdata.org/gbd-cohort

**Features**:
- Birth cohort analysis
- Probability of death
- Life expectancy

**Use cases**:
- Population aging analysis
- Long-term forecasting

## Disease-Specific Resources

### Cancer

**URL**: https://www.healthdata.org/cancer

**Resources**:
- Cancer incidence forecasts
- Cancer mortality forecasts
- Risk factor contributions
- Screening impact analysis

### Cardiovascular Disease

**URL**: https://www.healthdata.org/cardiovascular-disease

**Resources**:
- Heart disease forecasts
- Stroke forecasts
- Risk factor trends

### Diabetes

**URL**: https://www.healthdata.org/diabetes

**Resources**:
- Diabetes prevalence forecasts
- IGT and impaired fasting glucose
- Complication forecasts

### Respiratory Diseases

**URL**: https://www.healthdata.org/respiratory

**Resources**:
- COPD forecasts
- Asthma trends
- Risk factor analysis (smoking, air pollution)

## Risk Factor Data

### Behavioral Risks

| Risk | Data Source | Metrics |
|------|-------------|---------|
| Smoking | GBD | Prevalence, attributable deaths |
| Alcohol | GBD | Consumption, attributable burden |
| Diet | GBD | Dietary risks, attributable deaths |
| Physical activity | GBD | Inactivity prevalence |

### Environmental Risks

| Risk | Data Source | Metrics |
|------|-------------|---------|
| Air pollution | Satellite + ground | PM2.5, attributable deaths |
| Water/sanitation | GBD | Access, attributable disease |
| Temperature | Climate models | Extreme heat/cold deaths |

### Metabolic Risks

| Risk | Data Source | Metrics |
|------|-------------|---------|
| BMI | GBD | Mean BMI, obesity prevalence |
| Fasting glucose | GBD | Diabetes prevalence |
| Blood pressure | GBD | Hypertension prevalence |
| Cholesterol | GBD | Hyperlipidemia prevalence |

## Socio-Demographic Index (SDI)

**Description**: Composite indicator of development

**Components**:
1. Lag-distributed income per capita
2. Average educational attainment
3. Fertility rate (under 25)

**Categories**:
- High SDI: >0.81
- High-middle SDI: 0.70-0.81
- Middle SDI: 0.60-0.70
- Low-middle SDI: 0.45-0.60
- Low SDI: <0.45

**Use**: Stratify health outcomes by development level

## Health-Adjusted Life Expectancy (HALE)

**Description**: Life expectancy adjusted for health state

**Calculation**:
```
HALE = Life expectancy - Years lived with disability
```

**Data available by**:
- Country
- Age
- Sex
- Year

## Forecasting Methods

### Deterministic Scenarios

IHME uses five scenarios for forecasting:

1. **Reference** - Most likely future based on trends
2. **Better** - Optimistic risk factor trends
3. **Worse** - Pessimistic risk factor trends
4. **Best** - Aggressive improvement targets
5. **SDI Progress** - Development-based improvements

### Forecast Models

| Model Type | Use Case | Example |
|------------|----------|---------|
| Time series | Stable trends | Life expectancy |
| Regression | SDI relationships | Disease burden |
| Risk-decomposition | Risk factor impact | Smoking-attributable deaths |
| Microsimulation | Individual risk | CVD forecasting |

## Access and API

### Web Interface

**URL**: https://vizhub.healthdata.org/

**Features**:
- Interactive visualizations
- Data download
- Custom queries

### API Access

**Base URL**: http://ghdx.healthdata.org/

**Authentication**: Free registration required

**Rate limits**: 1000 requests/day

**Python example**:
```python
import requests

IHME_BASE = "http://ghdx.healthdata.org/api"

def get_forecast(location, cause, scenario="reference"):
    """Get IHME forecast data."""
    url = f"{IHME_BASE}/forecast"
    params = {
        "location": location,
        "cause": cause,
        "scenario": scenario
    }
    response = requests.get(url, params=params, timeout=30)
    return response.json()
```

## Data Integration

### GBD + Market Sizing

**Step 1**: Get incidence from GBD
**Step 2**: Apply diagnosis/testing rates
**Step 3**: Apply biomarker prevalence
**Step 4**: Apply treatment eligibility
**Step 5**: Apply access rates

### IHME + Pricing

**Use SDI** to adjust pricing assumptions:
- High SDI: Higher prices (US, EU)
- Middle SDI: Moderate prices (China, Brazil)
- Low SDI: Lower prices (India, Africa)

### IHME + Competitive Landscape

**Use forecast trends** to assess:
- Market growth potential
- Entry timing
- Product differentiation

## Validation and Cross-Reference

### Cross-Check Sources

| IHME Data | Cross-Reference | Discrepancy Handling |
|-----------|-----------------|---------------------|
| Incidence | Local registries | Use registry if available |
| Mortality | WHO mortality | Take average |
| Prevalence | Literature reviews | Use IHME trend + local prevalence |

### Limitations

| Limitation | Mitigation |
|------------|-------------|
| Data lag (1-2 years) | Forecast to current year |
| Uncertainty intervals | Use bounds for scenarios |
| Aggregation | Apply literature for subgroups |

## Additional Resources

- **IHME Website**: https://www.healthdata.org/
- **GHDX**: http://ghdx.healthdata.org/
- **GBD 2019**: http://ghdx.healthdata.org/gbd-2019
- **Viz Hub**: https://vizhub.healthdata.org/
- **Publications**: https://www.healthdata.org/research-articles

## Citation

When using IHME data:

```
Global Burden of Disease Collaborative Network.
Global Burden of Disease Study 2019 (GBD 2019).
Institute for Health Metrics and Evaluation (IHME), 2020.
```
