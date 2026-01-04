# USPTO Patent API Reference

US Patent and Trademark Office APIs for patent searching and analysis.

## Base URLs

| API | Base URL | Description |
|-----|----------|-------------|
| Patent Examination Data | https://developer.uspto.gov/ds-api | Patent prosecution data |
| Patent Search | https://developer.uspto.gov/ds-api-docs | Patent search |
| Patent View | https://patentsview.org/api-doc | Patent bulk data |

## Authentication

Most USPTO APIs require an API key.

**Get API key**: https://developer.uspto.gov/

**Header format**:
```
Authorization: Bearer {api_key}
```

## Patent Search API

### Search Patents

```
GET /search?query={query}
```

**Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| query | string | Search query |
| start | integer | Start index (default 0) |
| rows | integer | Results per page (max 100) |
| sort | string | Sort field |
| facet | boolean | Enable faceting |

**Query Syntax**:

```
# By keyword
invention-title:"cancer treatment"

# By assignee
assignee-entity-name:"AstraZeneca"

# By inventor
inventor-name:["John Smith"]

# By date
patent-date:[20200101 TO 20251231]

# By classification
cpc-field-groups:["A61K31/"]

# Complex query
assignee-entity-name:"Merck" AND invention-title:"EGFR"
```

**Response**:
```json
{
  "query": {},
  "responseHeader": {
    "status": 0,
    "QTime": 45
  },
  "response": {
    "numFound": 1234,
    "start": 0,
    "docs": [
      {
        "patentId": "US8772358B2",
        "inventionTitle": "Mutant selective EGFR inhibitors",
        "assigneeEntityName": "AstraZeneca AB",
        "patentDate": "2014-07-08",
        "cpc": ["A61K31/519", "C07D239/26"]
      }
    ]
  }
}
```

## Patent Examination Data API (PED)

### Get Prosecution History

```
GET /ped/{patent_number}
```

**Available Data**:
- Office actions
- Examiner reports
- Applicant responses
- File history

**Example**:
```bash
curl "https://developer.uspto.gov/ds-api/ped/v2/US8772358?api_key={key}"
```

## Patent View API

### Bulk Patent Data

```
POST {data_url}
```

**Available Endpoints**:
| Endpoint | Description |
|----------|-------------|
| `/patent` | Patent bibliographic data |
| `/assignee` | Assignee information |
| `/inventor` | Inventor information |
| `/cpc` | CPC classifications |
| `/uspc` | USPC classifications |
| `/location` | Geographic data |

**Query Format**:
```json
{
  "q": {
    "patent_number": "US8772358"
  },
  "f": ["patent_number", "patent_title", "patent_date"]
}
```

**Example**:
```bash
curl -X POST "https://patentsview.org/api/patents/query" \
  -H "Content-Type: application/json" \
  -d '{"q":{"patent_number":"US8772358"},"f":["patent_number","patent_title"]}'
```

## Classification Systems

### CPC (Cooperative Patent Classification)

**Format**: A Section B Subclass Group

| Section | Description |
|---------|-------------|
| A | Human Necessities |
| B | Performing Operations |
| C | Chemistry |
| D | Textiles |
| E | Fixed Constructions |
| F | Mechanical Engineering |
| G | Physics |
| H | Electricity |

**Relevant for Drug Discovery**:
- `A61K`: Preparations for medical purposes
- `A61P`: Specific therapeutic activity
- `C07`: Organic chemistry
- `C12`: Biochemistry

**Example**:
```
A61K31/519: Heterocyclic compounds (e.g., quinazoline TKIs)
A61P35/00: Antineoplastic agents
```

### USPC (United States Patent Classification)

Being phased out in favor of CPC but still in legacy data.

## Patent Status Checks

### Patent Public Search

**URL**: https://ppubs.uspto.gov/

**API**: No public API, use web scraping or bulk data downloads.

### Status Information

| Status | Description |
|--------|-------------|
| Granted | Patent issued |
| Expired | Patent term expired |
| Abandoned | Prosecution abandoned |
| Pending | Under examination |
| Reinstated | Abandoned then revived |

## Patent Expiry Calculation

### Standard Term

**Utility patents**: 20 years from filing
**Design patents**: 15 years from grant
**Plant patents**: 20 years from filing

### Term Extensions

| Extension Type | Max Duration | Reason |
|----------------|--------------|--------|
| Patent Term Extension | 5 years | FDA review delay |
| Terminal Disclaimer | varies | Double patenting |
| Reissue | varies | Error correction |

### Calculate Expiry

```python
def calculate_expiry(filing_date, extensions=0):
    """Calculate patent expiry date."""
    # Base term: 20 years from filing
    expiry = filing_date + timedelta(days=20*365)

    # Add extensions (e.g., US PTE)
    expiry += timedelta(days=extensions*365)

    return expiry
```

## Patent Family Analysis

### Simple Family

Patents with the same priority application.

### Extended Family

Patents with related applications across jurisdictions.

**Retrieval**: Use INPADOC or commercial services.

## Key Patent Fields

| Field | Description | Example |
|-------|-------------|---------|
| patent_id | Patent number | US8772358B2 |
| invention-title | Title | "Mutant selective EGFR inhibitors" |
| abstract | Abstract | Brief summary |
| claims | Claims | Independent/dependent claims |
| description | Description | Detailed disclosure |
| assignee | Assignee | "AstraZeneca AB" |
| inventors | Inventors | ["M.R.V. Finlay", "S. Ward"] |
| application-number | Application number | US13/258,067 |
| filing-date | Filing date | 2010-06-09 |
| grant-date | Grant date | 2014-07-08 |
| priority-date | Priority date | 2009-10-12 |
| expiry-date | Expiry date | 2033-06-09 |
| cpc | CPC classifications | A61K31/519 |
| citations | Citations | Prior art references |
- Family members: US, EP, JP, CN

## Search Strategies

### Drug Discovery Patents

```
# By scaffold
invention-title:"quinazoline" AND A61K

# By target
invention-title:"EGFR" AND (inhibitor OR antagonist)

# By disease
invention-title:"NSCLC" AND treatment

# By assignee and disease
assignee-entity-name:"AstraZeneca" AND invention-title:"cancer"

# By combination
assignee-entity-name:"Merck" AND invention-title:"KRAS" AND A61P
```

### FTO Search Strategy

1. **Scope**: Define claims and jurisdiction
2. **Search**: Broad keywords + classifications
3. **Filter**: Exclude expired, unrelated
4. **Analyze**: Claim scope vs product
5. **Assess**: Blocking vs non-blocking

## Rate Limits

| API | Limit | Notes |
|-----|-------|-------|
| Patent Search | 50 req/day | No key |
| Patent Search | 5000 req/day | With key |
| Patent View | 60 req/min | IP-based |
| PED API | 500 req/day | Per key |

## Python Integration

```python
import requests

API_KEY = "your_api_key"
BASE = "https://developer.uspto.gov/ds-api"

def search_patents(query, start=0, rows=20):
    """Search USPTO patents."""
    url = f"{BASE}/search"
    params = {
        "query": query,
        "start": start,
        "rows": rows,
        "api_key": API_KEY
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()

def get_patent_family(patent_id):
    """Get patent family members."""
    # Use commercial service or EPO for family data
    pass
```

## Additional Resources

- **USPTO Patent Search**: https://ppubs.uspto.gov/
- **USPTO API Portal**: https://developer.uspto.gov/
- **PatentView**: https://patentsview.org/
- **Google Patents**: https://patents.google.com/
