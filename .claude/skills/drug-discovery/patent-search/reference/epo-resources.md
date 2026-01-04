# EPO Patent Resources Reference

European Patent Office resources for patent searching and analysis.

## Key Resources

### Espacenet

**URL**: https://worldwide.espacenet.com/

Free patent database covering 100+ million documents worldwide.

**Coverage**:
- EP patents (European Patent Office)
- WIPO/PCT applications
- National patents (50+ countries)
- Machine translations

### Register Plus

**URL**: https://register.epo.org/

Legal status and register data for European patents.

**Data includes**:
- Application/grant status
- Opposition/appeal status
- Renewal information
- Representative details

### European Patent Register

**API**: No public API, use bulk data downloads.

### OPS (Open Patent Services)

**Documentation**: https://www.epo.org/searching-for-patents/technical/ops.html

REST API for patent data access.

**Registration required**: Free registration needed.

## OPS API Endpoints

### Base URL

```
https://ops.epo.org/3.2/
```

### Authentication

OAuth2 client credentials flow required.

**Get credentials**: https://developers.epo.org/

### Endpoints

#### Bibliographic Data

```
GET /rest-services/register/application/{docdb_id}/biblio
```

**Response**: Bibliographic data (title, abstract, applicant, inventor)

#### Full Text

```
GET /rest-services/register/application/{docdb_id}/fulltext
```

**Response**: Full patent document (description, claims)

#### Family Data

```
GET /rest-services/family/application/{docdb_id}
```

**Response**: Simple and extended family members

#### Legal Status

```
GET /rest-services/register/application/{docdb_id}/legal
```

**Response**: Legal status events

#### Images

```
GET /rest-services/register/application/{docdb_id}/images
```

**Response**: Full document as PDF

### Document ID Formats

| Format | Example | Description |
|--------|---------|-------------|
| DOCDB | EP3274566 | Country + number |
| EPODoc | ep-3274566-a1 | Lowercase country + number + kind |
| Original | EP3274566A1 | Original publication format |

## European Patent Procedure

### Grant Timeline

```
Filing (18 months publication)
         ↓
Search (ESR issued)
         ↓
Examination (often 2-5 years)
         ↓
Intention to Grant
         ↓
Grant & Translation
         ↓
Validation (designated states)
         ↓
Opposition Period (9 months)
         ↓
Maintenance (up to 20 years)
```

### Timeframes

| Stage | Typical Duration |
|-------|------------------|
| Publication | 18 months from priority |
| Examination | 2-5 years from request |
| Grant | 3-7 years from filing |
| Opposition | 9 months from grant |
| Appeal | 2-4 years |

### Patent Term

**Standard**: 20 years from filing date
**SPCs**: Up to 5 years extension for pharmaceuticals
**Pediatric extensions**: Additional 6 months possible

## EPO Classifications

### ECLA (European Classification)

Similar to IPC but more granular.

Being phased out in favor of CPC.

### CPC (Cooperative Patent Classification)

Joint EPO/USPTO classification system.

**Format**: Section Class Subclass/Group

**Example**: `A61K31/519`

Relevant sections for drug discovery:
- **A61K**: Preparations for medical, dental, or toilet purposes
- **A61P**: Specific therapeutic activity of chemical compounds
- **C07**: Heterocyclic compounds
- **C12**: Biochemistry, microbiology

## EPO Search Strategies

### By Classification

```
cpc:(A61K31 OR A61P35)
```

### By Applicant

```
applicant:(astrazeneca)
pa:"AstraZeneca"
```

### By Inventor

```
inventor:(smith)
```

### By Keywords

```
ti:(EGFR AND inhibitor)
ab:(quinazoline AND NSCLC)
```

### By Priority

```
pr:"EP20110000000"
```

### Combined Query

```
pa:(astrazeneca) AND ti:(EGFR) AND cpc:(A61K31)
```

## EPO Data via Commercial Sources

### Derwent

**Coverage**: 50+ patent authorities
**Value-add**: Enhanced titles, patent family, chemical indexing

### PatBase

**Coverage**: 100+ authorities
**Value-add**: Full text, machine translation, family analysis

### Orbit Intelligence

**Coverage**: 100+ authorities
**Value-add**: Landscape analysis, citation networks

## EPO Oppositions

### Grounds for Opposition

1. Lack of novelty (Article 54)
2. Lack of inventive step (Article 56)
3. Not patentable subject matter (Article 52-53)
4. Insufficient disclosure (Article 83)

### Notable Oppositions (Oncology)

| Patent | Subject | Outcome |
|--------|---------|---------|
| EP1731811 | Erlotinib polymorph | Maintained |
| EP2068687 | Lapatinib form | Maintained (amended) |
| EP2216378 | Crizotinib | Maintained (amended) |
| EP2855660 | Osimertinib | Maintained |

## EPO Appeal Decisions

### Board of Appeal Structure

- **Technical Boards**: 20+ boards organized by technology
- **Enlarged Board**: Points of law referred by technical boards

### Key Decisions (Drug Discovery)

| Decision | Topic | Principle |
|----------|-------|-----------|
| G0002/08 | Medical use claims | "Swiss-type" claims |
| G0001/03 | Inventive step | Problem-solution approach |
| G0002/16 | Patents for SEPs | FRAND commitments |

## European Validation

### Designated States

EPO patents must be validated in designated member states.

**Key countries for pharma**:
- Germany (DE)
- France (FR)
- UK (GB)
- Switzerland (CH)
- Netherlands (NL)
- Belgium (BE)

**Validation requirements**:
- Translation (where required)
- Validation fee
- Appointment of representative

## Unitary Patent & Unified Patent Court (UPC)

### Unitary Patent

**Coverage**: 17 EU member states (as of 2024)
**Cost**: Single validation fee
**Language**: English (no translations required)

### Unified Patent Court

**Jurisdiction**: Contracting member states
**Scope**: Unitary patents and classic EP patents (opt-out available)

## Comparison: EPO vs USPTO

| Aspect | EPO | USPTO |
|--------|-----|--------|
| Term | 20 years from filing | 20 years from filing |
| Extension | SPC (max 5 years) | PTE (max 5 years) |
| Opposition | 9-month post-grant | Post-grant review |
| Continuation | No | Yes |
| First to file | Yes | Yes (since 2013) |
| Grace period | 6 months (priority) | 1 year (public disclosure) |

## Python Integration (OPS)

```python
import requests
from requests_oauth2 import OAuth2

# OAuth2 client credentials
client_id = "your_client_id"
client_secret = "your_secret"

token_url = "https://ops.epo.org/oauth2/token"
auth = OAuth2(client_id, client_secret, token_url)

# Get bibliographic data
def get_biblio(docdb_id):
    url = f"https://ops.epo.org/3.2/rest-services/register/application/{docdb_id}/biblio"
    headers = {"Authorization": f"Bearer {auth.get_token()}"}
    response = requests.get(url, headers=headers, timeout=30)
    return response.json()

# Get family data
def get_family(docdb_id):
    url = f"https://ops.epo.org/3.2/rest-services/family/application/{docdb_id}"
    headers = {"Authorization": f"Bearer {auth.get_token()}"}
    response = requests.get(url, headers=headers, timeout=30)
    return response.json()
```

## Rate Limits (OPS)

| Access Level | Requests/Minute | Requests/Week |
|--------------|-----------------|---------------|
| Free | 60 | 1200 |
| Registered | 60 | 1200 |
| Commercial | Custom | Custom |

## Additional Resources

- **EPO Search**: https://worldwide.espacenet.com/
- **EPO Register**: https://register.epo.org/
- **OPS Documentation**: https://www.epo.org/searching-for-patents/technical/ops.html
- **UPC Website**: https://www.unified-patent-court.org/
