# GBD (Global Burden of Disease) API Reference

Global Burden of Disease database APIs for epidemiology data.

## Overview

The Global Burden of Disease (GBD) study is the most comprehensive effort to measure epidemiological levels and trends worldwide.

**Institution**: Institute for Health Metrics and Evaluation (IHME)
**URL**: http://ghdx.healthdata.org/

## Access Options

| Access Method | Cost | Coverage | Update Frequency |
|---------------|------|----------|------------------|
| GBD Results Tool | Free | Pre-computed results | Annual |
| GBD API | Free | Query access | Real-time |
| Data Downloads | Free | Full datasets | Annual |
| Custom Analysis | Contact | Request | Varies |

## GBD Results Tool API

### Base URL

```
http://ghdx.healthdata.org/gbd-results-tool
```

### API Endpoints

#### Get Data Records

```
GET /api/data_records
```

**Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| location_id | integer | Location (geography) ID |
| year_id | integer | Year ID |
| sex_id | integer | Sex (1=male, 2=female, 3=both) |
| age_id | integer | Age group ID |
| cause_id | integer | Cause of disease ID |
| metric_id | integer | Metric (1=deaths, 3=incidence, 4=prevalence) |
| measure_id | integer | Measure (1=death, 5=incidence, 6=prevalence) |

**Example**:
```bash
curl "http://ghdx.healthdata.org/api/records?location_id=1&year_id=2019&cause_id=5&measure_id=6"
```

### Location IDs

| ID | Location | Type |
|----|----------|------|
| 1 | Global | Aggregate |
| 6 | China | Country |
| 8 | Japan | Country |
| 102 | United States | Country |
| 195 | Germany | Country |
| 214 | France | Country |

### Cause IDs (Cancer)

| ID | Cause | Parent |
|----|-------|--------|
| 448 | Neoplasms | Category |
| 449 | Digestive system cancers | Subcategory |
| 450 | Colon and rectum cancers | Specific |
| 452 | Stomach cancer | Specific |
| 456 | Respiratory cancers | Subcategory |
| 457 | Tracheal, bronchus, lung cancer | Specific |
| 462 | Breast cancer | Specific |
| 464 | Prostate cancer | Specific |

### Age Group IDs

| ID | Age Group |
|----|-----------|
| 1 | <5 years |
| 2 | 5-9 years |
| 3 | 10-14 years |
| ... | ... |
| 11 | 80-84 years |
| 12 | 85+ years |
| 22 | Age-standardized |
| 235 | All ages (combined) |

### Metric IDs

| ID | Metric | Description |
|----|--------|-------------|
| 1 | Number | Count |
| 2 | Percent | Percentage |
| 3 | Rate | Per 100,000 |
| 4 | Percent change | Year-over-year |

### Measure IDs

| ID | Measure | Description |
|----|---------|-------------|
| 1 | Deaths | Number of deaths |
| 2 | DALYs (Disability-Adjusted Life Years) | Health burden |
| 3 | YLLs (Years of Life Lost) | Premature mortality |
| 4 | YLDs (Years Lived with Disability) | Morbidity |
| 5 | Incidence | New cases |
| 6 | Prevalence | Existing cases |

## GBD Data Downloads

### Download Formats

| Format | URL Pattern | Use Case |
|--------|-------------|----------|
| CSV | Direct download | Spreadsheet analysis |
| H5 (HDF5) | Direct download | Programmatic access |
| RDS | Direct download | R analysis |

### Download Directories

```
http://ghdx.healthdata.org/record/gbd-data-2020-download
http://ghdx.healthdata.org/record/gbd-data-2019-download
```

## Common Epidemiology Queries

### Lung Cancer Incidence by Country

```
Measure: Incidence (5)
Cause: Tracheal, bronchus, lung cancer (457)
Metric: Rate (3)
Year: Most recent
Age: Age-standardized (22)
Sex: Both (3)
```

### Cancer Prevalence Global

```
Measure: Prevalence (6)
Cause: Neoplasms (448)
Metric: Number (1)
Location: Global (1)
Year: 2019
```

### Mortality by Age Group

```
Measure: Deaths (1)
Cause: Specific cancer
Metric: Number (1)
Location: Country
Year: 2019
Age: All ages
```

## IHME Data Resources

### GBD Compare

**URL**: https://vizhub.healthdata.org/gbd-compare

Interactive visualization tool for GBD data.

**Features**:
- Single country maps
- Time trends
- Age patterns
- Risk factor attribution

### GBD Heat Map

**URL**: https://vizhub.healthdata.org/gbd-heatmap

Heat map visualization by country, cause, year.

### GBD Arrow Diagram

**URL**: https://vizhub.healthdata.org/gbd-arrow-diagram

Decomposition of changes in health outcomes.

## Country-Specific Databases

### China

| Database | URL | Coverage |
|----------|-----|----------|
| China Cancer Registry | http://www.chinacancercn.org/ | National registry |
| China CDC | http://www.chinacdc.cn/ | Epidemiology |

### United States

| Database | URL | Coverage |
|----------|-----|----------|
| SEER | https://seer.cancer.gov/ | Cancer statistics |
| CDC WONDER | https://wonder.cdc.gov/ | Mortality/morbidity |

### Europe

| Database | URL | Coverage |
|----------|-----|----------|
| ECIS | https://ecis.jrc.ec.europa.eu/ | EU cancer info |
| WHO Europe | https://www.euro.who.int/ | Regional health |

### Global

| Database | URL | Coverage |
|----------|-----|----------|
| WHO Cancer | https://www.iarc.who.int/ | IARC databases |
| GLOBOCAN | https://gco.iarc.fr/ | Cancer estimates |

## Integration with Market Sizing

### Patient Funnel Construction

```
Incidence (GBD)
     ↓ (× diagnosis rate)
Diagnosed Cases
     ↓ (× testing rate)
Tested Population
     ↓ (× biomarker rate)
Biomarker Positive
     ↓ (× eligibility rate)
Treatment Eligible
     ↓ (× access rate)
Addressable Market
```

### Example Calculation (EGFR+ NSCLC in China)

1. **Lung cancer incidence (GBD)**: 850,000 (China, 2024)
2. **NSCLC portion**: 85% = 722,500
3. **Tested rate**: 70% = 506,000
4. **EGFR mutation rate**: 40% (Asian) = 202,000
5. **Treatment eligible**: 80% = 161,000
6. **Access**: 65% = 105,000

**Addressable population**: 105,000

## Rate Limiting

| Access Type | Limit |
|-------------|-------|
| Web interface | None |
| API | 1000 requests/day |
| Download | 5 concurrent |

## Authentication

Most GBD resources require free registration.

**Register**: http://ghdx.healthdata.org/user/register

**API Key**: Required for some endpoints

## Python Integration

```python
import requests

GBD_BASE = "http://ghdx.healthdata.org/gbd-results-tool"

def get_epidemiology(location_id, cause_id, measure_id, year_id):
    """Fetch GBD epidemiology data."""
    url = f"{GBD_BASE}/api/records"
    params = {
        "location_id": location_id,
        "cause_id": cause_id,
        "measure_id": measure_id,
        "metric_id": 3,  # Rate
        "year_id": year_id,
        "age_id": 22,  # Age-standardized
        "sex_id": 3  # Both sexes
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()

def get_cancer_incidence(location, year):
    """Get cancer incidence rate."""
    # Cause 457 = Lung cancer
    # Measure 5 = Incidence
    data = get_epidemiology(location, 457, 5, year)
    return data
```

## Additional Resources

- **GHDX**: http://ghdx.healthdata.org/
- **IHME**: https://www.healthdata.org/
- **GBBD 2020**: http://ghdx.healthdata.org/gbd-2020
- **Data Visualizations**: https://vizhub.healthdata.org/

## Best Practices

1. **Use age-standardized rates** for comparisons across populations
2. **Check data year** - GBD lags by 1-2 years
3. **Combine multiple sources** - validate with local registries
4. **Document assumptions** - e.g., biomarker rates from literature
5. **Update annually** - new GBD releases each year
