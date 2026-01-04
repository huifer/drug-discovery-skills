# Patent Landscape Reference

Comprehensive reference for analyzing patent landscapes in drug discovery.

## Overview

**Patent landscape analysis** assesses intellectual property barriers, freedom-to-operate (FTO), and white space opportunities for drug targets.

## Patent Types

### Primary Patent Categories

| Type | Description | Term | Relevance |
|------|-------------|------|----------|
| **Composition of matter** | New chemical entity | 20 years from filing | Highest value |
| **Method of use** | New indication | 20 years from filing | Indication expansion |
| **Formulation** | New dosage form | 20 years from filing | Lifecycle extension |
| **Process** | Synthesis method | 20 years from filing | Manufacturing |
| **Combination** | Drug combinations | 20 years from filing | Combination therapy |

### Patent Families

| Family type | Definition | Strategic value |
|-------------|------------|-----------------|
| **Originator** | First-filed patent | Core protection |
| **Continuation** | Same disclosure, broader claims | Expansion |
| **Divisional** | Split from parent | Multiple aspects |
| **Continuation-in-part** | New matter added | Enhancement |

## Patent Databases

### Public Resources

| Database | Coverage | Cost | URL |
|----------|----------|------|-----|
| **USPTO** | US patents | Free | uspto.gov |
| **EPO** | European patents | Free | epo.org |
| **WIPO** | PCT applications | Free | wipo.int |
| **Google Patents** | Worldwide | Free | patents.google.com |
| **Lens.org** | Worldwide, analytics | Free | lens.org |

### Commercial Databases

| Database | Coverage | Features |
|----------|----------|----------|
| **Derwent** | Curated, enhanced | Value-added indexing |
| **PatBase** | Worldwide | Full-text search |
| **Orbit** | Portfolio analytics | Competitive intelligence |
| **Thomson Innovation** | Integrated platform | Landscape analysis |

## Patent Search Strategy

### Search Elements

| Element | Examples | Search syntax |
|---------|----------|---------------|
| **Target** | EGFR, "Epidermal Growth Factor" | TITLE/ABST/CLAIMS |
| **Compound class** | Quinazoline, "Pyrimidine" | Chemical names |
| **Company** | AstraZeneca, "Genentech" | Assignee field |
| **Inventor** | Key scientist names | Inventor field |
| **Patent number** | US1234567, WO2023/... | Patent number |

### Boolean Operators

| Operator | Function | Example |
|----------|----------|---------|
| AND | Combine concepts | EGFR AND inhibitor |
| OR | Synonyms | (cancer OR neoplasm) |
| NOT | Exclude | quinazoline NOT known |
| NEAR | Proximity | inhibitor NEAR/5 EGFR |

### Search Syntax Examples

```
# Basic target search
TITLE("EGFR") AND CLAIMS("inhibitor")

# Company-specific
ASSIGNEE("AstraZeneca") AND ABST("EGFR")

# Chemical class
(quinazoline OR "pyrido[2,3-d]pyrimidine") AND ("kinase inhibitor")

# Exclude prior art
(EGFR AND inhibitor) NOT (PD198306 OR US5047444)
```

## Claim Analysis

### Claim Types

| Claim type | Scope | FTO impact |
|------------|-------|------------|
| **Independent** | Broadest protection | High |
| **Dependent** | Narrow, specific | Medium |
| **Method** | Use, treatment | Medium |
| **Composition** | Specific compounds | High |
| **Markush** | Chemical family | Very High |

### Claim Scope Assessment

| Scope indicator | Example |
|----------------|---------|
| Very broad | "A compound of Formula I" |
| Broad | "A quinazoline derivative" |
| Narrow | "Compound of Example 1" |
| Very narrow | "Compound with specific substituents" |

## Freedom to Operate (FTO)

### FTO Assessment Process

```
1. Define product scope
   - Indication
   - Patient population
   - Dose/regimen
   - Manufacturing

2. Patent search
   - Composition claims
   - Method claims
   - Formulation claims

3. Claim analysis
   - Relevant patents identified
   - Claim scope assessment
   - Expiration dates

4. Risk assessment
   - Blocking patents
   - Validity assessment
   - Design-around options
```

### FTO Risk Levels

| Level | Description | Action |
|-------|-------------|--------|
| **Clear** | No blocking patents | Proceed |
| **Low risk** | Expired patents only | Proceed |
| **Medium risk** | Narrow claims possible | Consider design-around |
| **High risk** | Broad blocking patents | Reconsider or license |
| **Blocked** | Active broad patents | No-go without license |

## Patent Term Analysis

### Term Calculations

| Patent type | Term | From |
|-------------|------|------|
| Utility | 20 years | Filing date |
| Utility (US) | 17 years | Grant date (pre-1995) |
| Patent term extension | Up to 5 years | Approval date |
| Pediatric extension | 6 months | Approval |

### Expiration Tracking

| Patent number | Filing date | Expiration | Extension |
|---------------|-------------|------------|-----------|
| US5214123 | 1992-03-15 | 2012-03-15 | None |
| US7123456 | 2000-06-20 | 2020-06-20 | 3 years (2023) |
| US8765432 | 2010-01-10 | 2030-01-10 | None |

## White Space Analysis

### Opportunity Assessment

| Area | Patent density | Opportunity |
|------|----------------|------------|
| Novel mechanism | Low | High |
| New indications | Low-Medium | Medium-High |
| Formulations | High | Low |
| Delivery methods | Medium | Medium |
| Combination therapies | Medium | Medium |

### White Space Identification

1. **Keyword gap analysis**: Unclaimed chemical space
2. **Structural analysis**: Novel scaffolds not patented
3. **Mechanism gaps**: Untargeted mechanisms
4. **Indication gaps**: Unclaimed indications

## Competitive IP Analysis

### Portfolio Assessment

| Company | Portfolio size | Key patents | Expiration window |
|---------|----------------|-------------|-------------------|
| Market leader | 50+ | Broad composition | 2028-2035 |
| Follower | 20-50 | Narrow claims | 2025-2030 |
| New entrant | <20 | Method/use | 2030+ |

### Patent Strength Indicators

| Indicator | Strong | Weak |
|-----------|--------|------|
| Claim breadth | Broad | Narrow |
| Family size | Large (>10) | Small (<3) |
| Citations | Many forward cites | Few cites |
| Litigation | Defended | Untested |
| Oppositions | Survived | None |

## Design-Around Strategies

### Common Approaches

| Strategy | Description | Risk |
|----------|-------------|------|
| **Scaffold hop** | Different core | Medium |
| **Substituent change** | Modified groups | Low-Medium |
| **Isomer/prodrug** | Structural variation | Low |
| **Formulation** | New delivery | Low |
| **Combination** | New use | Medium |

### Design-Around Validation

1. **Patent search** for new structure
2. **Claim comparison** to original
3. **FTO assessment** of new design
4. **Validity assessment** of blocking patents

## Reporting Template

```markdown
## Patent Landscape: [Target]

### Summary

| Metric | Value |
|--------|-------|
| Active patents (US) | [N] |
| Active patents (ex-US) | [N] |
| Key patents expiring | [Year range] |
| Freedom to operate | [Assessment] |
| White space | [Areas] |

### Key Patents

| Patent | Assignee | Claims | Expiration |
|--------|----------|--------|------------|
| [Number] | [Company] | [Brief] | [Date] |

### FTO Assessment

[Detailed analysis]

### Opportunities

[White space identification]
```

## References

1. USPTO - "Manual of Patent Examining Procedure"
2. EPO - "Guidelines for Examination"
3. WIPO - "Patent Landscape Reports"
4. Lavid IP Law - "Pharma Patent Strategies"
