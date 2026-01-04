# Pipeline Data Sources Reference

Comprehensive reference for drug development pipeline data sources.

## Overview

**Pipeline data sources** provide information on drugs in development, clinical trials, and competitive intelligence.

## Commercial Databases

### Primary Sources

| Database | Coverage | Update frequency | Access |
|----------|----------|------------------|--------|
| **Citeline PharmacProjects** | Global pipeline, 70,000+ projects | Weekly | Subscription |
| **AdisInsight** | Pipeline, trials, deals | Daily | Subscription |
| **Medtrack** | Pipeline, companies | Weekly | Subscription |
| **Trialtrove** | Clinical trials focus | Weekly | Subscription |
| **IDMP** | Japanese pipeline | Monthly | Subscription |

### Citeline PharmacProjects

**Features**:
- Global drug development pipeline
- Company profiles and tracking
- Mechanism of action classification
- Therapeutic area categorization
- Status tracking (preclinical to approval)

**Data fields**:
- Drug name/code
- Company/developer
- Development phase
- Indication
- Mechanism of action
- Target
- Trial status
- Trial locations
- Estimated timelines

**API access**: REST API available

### AdisInsight (Springer)

**Features**:
- Drug development pipeline
- Clinical trial details
- Deal information
- Patent tracking
- Company intelligence

**Strengths**:
- High data accuracy
- Detailed trial information
- Comprehensive deal tracking

## Public Sources

### ClinicalTrials.gov

**US trial registry** - NIH-mandated database:

| Field | Description |
|-------|-------------|
| NCT number | Unique trial identifier |
| Status | Recruiting, active, completed |
| Phase | Phase 1, 2, 3, 4 |
| Indication | Disease/condition |
| Interventions | Drugs, procedures |
| Locations | Study sites |
| Dates | Start, completion, update |

**API**: REST API available at clinicaltrials.gov/api

**Search syntax**:
```
# By target
https://clinicaltrials.gov/api/query/full_studies?expr=EGFR

# By phase
https://clinicaltrials.gov/api/query/full_studies?expr=phase+2

# By company
https://clinicaltrials.gov/api/query/full_studies?expr=AstraZeneca
```

### EudraCT

**European trial registry** - EMA database:

| Field | Description |
|-------|-------------|
| EudraCT number | EU trial identifier |
| Sponsor | Trial sponsor |
| Countries | EU member states |
| Phase | Development phase |

**Access**: eudract.ema.europa.eu

### ChiCTR

**Chinese trial registry**:

| Field | Description |
|-------|-------------|
| ChiCTR number | Chinese trial ID |
| Sponsor | Chinese sponsor |
| Phase | Development phase |
| Status | Recruiting, active, completed |

**Access**: chictr.org.cn

### Other Public Registries

| Registry | Region | URL |
|----------|--------|-----|
| JapicCTI | Japan | japiccti.jp |
| CTRI | India | ctri.nic.in |
| ANZCTR | Australia/NZ | anzctr.org.au |
| IRCT | Iran | irct.ir |
| REPEC | Latin America | repec.org |

## Regulatory Sources

### FDA

**US Food and Drug Administration**:

| Resource | Content | Access |
|----------|---------|--------|
| **Drugs@FDA** | Approved drugs | accessdata.fda.gov |
| **Orange Book** | Approved products with therapeutics | fda.gov |
| **Purple Book** | Biosimilars | fda.gov |
| **Advisory Committees** | Meeting materials | fda.gov |

### EMA

**European Medicines Agency**:

| Resource | Content | Access |
|----------|---------|--------|
| **EPAR** | Assessment reports | ema.europa.eu |
| **Human medicines** | Authorizations | ema.europa.eu |
| **Medicines under evaluation** | Pipeline drugs | ema.europa.eu |

### PMDA

**Japanese Pharmaceuticals and Medical Devices Agency**:

| Resource | Content | Access |
|----------|---------|--------|
| **Approved drugs** | Japanese approvals | pmda.go.jp |
| **Review reports** | Assessment details | pmda.go.jp |

### NMPA

**Chinese National Medical Products Administration**:

| Resource | Content | Access |
|----------|---------|--------|
| **Approved drugs** | Chinese approvals | nmpa.gov.cn |
| **Drug registration** | Pipeline drugs | nmpa.gov.cn |

## Company Sources

### Public Companies

| Source | Content | Access |
|--------|---------|--------|
| **SEC filings (10-K)** | Pipeline disclosure | sec.gov |
| **Investor presentations** | Pipeline updates | Company websites |
| **Conference abstracts** | Early data | Conference sites |
| **Press releases** | Trial updates | Company/PR wires |

### Private Companies

| Source | Content | Access |
|--------|---------|--------|
| **Website** | Pipeline overview | Company sites |
| **LinkedIn** | Company updates | linkedin.com |
| **PitchBook** | Company data | Subscription |
| **Crunchbase** | Funding, deals | freemium |

## Conference Sources

| Conference | Timing | Content |
|------------|--------|---------|
| **ASCO** | June | Oncology data |
| **ESMO** | September | Oncology data |
| **AACR** | March/April | Cancer research |
| **ASH** | December | Hematology |
| **AHA** | November | Cardiovascular |
| **EASD** | September | Diabetes |
| **ATS** | May | Respiratory |
| **APHA** | November | Infectious disease |

## Data Integration

### Unified Data Model

```json
{
  "drug": {
    "name": "Generic/Code name",
    "company": "Developer",
    "target": "Molecular target",
    "mechanism": "Mechanism of action",
    "indications": ["List of indications"],
    "phase": {
      "indication": "Highest phase per indication",
      "global": "Overall development stage"
    },
    "trials": [
      {
        "id": "NCT number",
        "phase": 2,
        "status": "Recruiting",
        "locations": ["US", "China", "EU"],
        "start_date": "2023-01-01",
        "completion_date": "2025-12-31"
      }
    ],
    "regulatory": {
      "fda": {"status": "Approved", "date": "2020-01-15"},
      "ema": {"status": "Approved", "date": "2020-03-01"},
      "pmda": {"status": "Under review"}
    },
    "patents": {
      "composition": {"expiration": "2035"},
      "method": {"expiration": "2037"}
    }
  }
}
```

### Data Quality Considerations

| Issue | Impact | Mitigation |
|-------|--------|------------|
| Lag time | Outdated status | Cross-reference multiple sources |
| Terminology inconsistency | Duplicate entries | Standardize vocabulary |
| Geographic bias | Missing regions | Include regional registries |
| Company self-reporting | Over-optimism | Verify with independent sources |

## API Access

### Public APIs

| Source | API endpoint | Documentation |
|--------|-------------|---------------|
| ClinicalTrials.gov | clinicaltrials.gov/api | clinicaltrials.gov/api |
| Open Targets | platform.opentargets.org/api | opentargets.org |
| ChEMBL | ebi.ac.uk/chembl/api | ebi.ac.uk/chembl |
| DrugBank | go.drugbank.com/api | go.drugbank.com |

### Commercial APIs

| Source | API access | Documentation |
|--------|------------|---------------|
| Citeline | REST API | citeline.com |
| AdisInsight | REST API | springer.com |
| IQVIA | API available | iqvia.com |

## Best Practices

1. **Cross-reference** multiple sources for accuracy
2. **Update regularly** - pipeline changes weekly
3. **Include global data** - don't ignore China, Japan, EU
4. **Track changes** - monitor phase transitions
5. **Verify primary sources** - check trial registries
6. **Note data gaps** - acknowledge missing information
7. **Standardize terminology** - use consistent vocabularies

## References

1. ClinicalTrials.gov - "Protocol Data Element Definitions"
2. EMA - "European Clinical Trials Database"
3. Citeline - "PharmacProjects Data Dictionary"
