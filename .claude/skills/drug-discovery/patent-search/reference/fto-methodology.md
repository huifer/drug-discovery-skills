# Freedom to Operate (FTO) Methodology

Comprehensive guide for conducting FTO analysis in drug discovery.

## What is FTO?

Freedom to Operate (FTO) assesses whether a product or process can be commercialized without infringing third-party patents.

**Key point**: FTO ≠ clearance. It's risk assessment, not a guarantee.

## FTO Analysis Process

### 1. Define Scope

Define product/technology scope and geographic coverage.

**Elements**:
- **Product**: API, formulation, combination, use
- **Process**: Synthesis, purification, manufacturing
- **Use**: Indication, dosage, administration route
- **Geography**: Countries where you plan to operate

**Output**: Claim chart of product features to analyze.

### 2. Conduct Search

**Search breadth**: Broad to capture potential blocking patents.

**Search sources**:
- USPTO (US)
- EPO (Europe)
- WIPO/PCT (international)
- JPO (Japan)
- CNIPA (China)
- KIPO (Korea)
- CIPO (Canada)
- IP Australia

**Search terms**:
- Chemical structure (scaffold)
- Target protein (if applicable)
- Therapeutic area
- Known competitors
- Key inventors/assignees

**Search types**:
- Keyword
- Structure
- Classification (CPC/IPC)
- Citation (forward/backward)
- Family (full/extended)

### 3. Filter Results

Remove non-relevant patents.

**Exclusion criteria**:
- Expired patents
- Abandoned applications
- Different jurisdictions (if not operating there)
- Clearly unrelated technologies

**Focus on**:
- Granted patents (not just applications)
- Pending applications (may issue as patents)
- Relevant countries

### 4. Analyze Claims

**Independent vs dependent**:
- Independent claims: Broadest scope
- Dependent claims: Narrower scope

**Claim elements**: Map product features to claim limitations.

**Types of claims**:
| Type | Example | FTO Impact |
|------|---------|-------------|
| Composition | Compound of Formula I | High if product matches |
| Method of use | Method of treating NSCLC | High if same indication |
| Combination | A + B combination | High if similar combo |
| Formulation | Tablet comprising... | Medium - may design around |
| Process | Process for synthesizing | Medium - may use alternative |

### 5. Assess Risk

**Risk categories**:

| Risk Level | Description | Action |
|------------|-------------|--------|
| High | Product falls within claim scope | Design around, license, or abandon |
| Medium | Product similar but not identical | Monitor, consider design-around |
| Low | Claim narrow or product different | Document and monitor |
| None | Product outside claim scope | No action |

**Risk factors**:
- Claim scope (broad vs narrow)
- Patent term (years remaining)
- Jurisdiction importance
- Patentee's enforcement history
- Validity of patent

### 6. Report Findings

**FTO report sections**:
1. Executive summary
2. Scope of analysis
3. Search methodology
4. Relevant patents (blocking and non-blocking)
5. Claim analysis
6. Risk assessment
7. Recommendations
8. Monitoring plan

## Claim Mapping Example

### Patent Claim

> 1. A compound of Formula I:
>    ```
>    Ar1—NH—CH2—Ar2
>    ```
>    wherein Ar1 is optionally substituted quinazoline, and
>    Ar2 is optionally substituted phenyl or pyridyl.

### Product

Osimertinib: N-(2-((2-(dimethylamino)ethyl)(methyl)amino)-4-methoxy-5-((4-(1-methyl-1H-indol-3-yl)pyrimidin-2-yl)amino)phenyl)acrylamide

### Claim Mapping

| Claim Element | Product | Match? |
|---------------|---------|--------|
| Compound of Formula I | Complex structure (not simple Ar1—NH—CH2—Ar2) | No |
| Ar1 = quinazoline | No quinazoline core | No |
| Ar2 = phenyl/pyridyl | Pyrimidine (not pyridyl) | No |
| Linker = —NH—CH2— | Different linker | No |

**Conclusion**: Product does NOT fall within claim scope.

## Design-Around Strategies

### Chemical Modifications

1. **Core scaffold change**
   - Different heterocycle
   - Ring size variation
   - Bridged/fused systems

2. **Substituent changes**
   - Different substituents
   - Different substitution pattern
   - Isosteric replacement

3. **Linker modifications**
   - Length variation
   - Functional group change
   - Rigidification

### Combination Strategies

1. **Different combinations**
   - Change one component
   - Adjust ratios
   - Sequential administration

2. **Formulation changes**
   - Different dosage form
   - Different excipients
   - Modified release

### Use Strategies

1. **Different indication**
   - Alternative disease
   - Different stage
   - Subpopulation

2. **Different administration**
   - Different route
   - Different regimen
   - Different dose

## Common FTO Pitfalls

| Pitfall | Solution |
|---------|----------|
| Narrow search scope | Search broadly, multiple jurisdictions |
| Ignoring pending applications | Monitor application status |
| Overlooking divisions/continuations | Check full family |
| Missing foreign patents | Search major jurisdictions |
| Ignoring expiry dates | Check term, extensions, SPCs |
| Relying on abstracts | Read claims in full |
| Assuming validity | Consider validity challenges |
| One-time analysis | Continuous monitoring needed |

## Patent Term Considerations

### Standard Term

- Utility patents: 20 years from filing
- Design patents: 15 years from grant

### Extensions

| Country | Extension Type | Max Extension |
|---------|----------------|---------------|
| US | Patent Term Extension (PTE) | 5 years |
| EU | Supplementary Protection Certificate (SPC) | 5 years |
| Japan | Patent Term Extension | 5 years |
| China | Patent Term Extension | No SPC |

### Pediatric Extensions

| Country | Pediatric Extension |
|---------|-------------------|
| US | 6 months (if granted) |
| EU | 6 months (if granted) |
| Japan | 6 months (if granted) |

### Expiry Calculation

```
Expiry Date = Filing Date + 20 years + Extensions
```

**Note**: Some jurisdictions (US, EU) allow patent term adjustment for regulatory delays.

## Monitoring Strategy

### Ongoing Monitoring

1. **New publications**
   - Weekly automated searches
   - Monitor competitor filings
   - Alert on relevant classifications

2. **Status changes**
   - Grant of pending applications
   - Expiry of relevant patents
   - Opposition/appeal outcomes

3. **Competitor activity**
   - New patent filings
   - Patent acquisitions
   - Enforcement actions

### Monitoring Frequency

| Activity | Frequency |
|----------|-----------|
| Automated alerts | Weekly |
| Manual review | Monthly |
| Full re-analysis | Quarterly or annually |
| Competitive landscape | Semi-annually |

## Working with Counsel

### When to Involve Patent Counsel

1. **Before filing**: Pre-grant FTO
2. **Before clinical trials**: Confirm freedom for testing
3. **Before launch**: Full FTO clearance
4. **After enforcement actions**: Immediate review

### Counsel Deliverables

| Deliverable | When Needed |
|-------------|-------------|
| Search report | Early stage |
| Claim mapping | Medium-high risk patents |
| Validity opinion | High-risk blocking patents |
- Non-infringement opinion | High-risk scenarios |

## Documentation

### FTO File Contents

- Search queries and results
- Relevant patent documents
- Claim mapping analysis
- Risk assessment matrix
- Legal opinions
- Design-around proposals
- Monitoring reports

### Retention

Keep FTO files for:
- Life of product + 5 years
- Or until patents expire
- Or until litigation period passes

## Resources

### Search Tools

- **Commercial**: Derwent, PatBase, Orbit
- **Free**: Espacenet, Google Patents, USPTO Public Search
- **Chemical**: SciFinder, Reaxys

### Classification Guides

- CPC: https://www.cpcinfo.org/
- IPC: https://www.wipo.int/classifications/ipc/

### Legal Resources

- EPO Guidelines: https://www.epo.org/law-practice/legal-texts/guidelines.html
- USPTO MPEP: https://www.uspto.gov/patents/laws/examiners-handbook

## Sample FTO Checklist

- [ ] Define product scope and jurisdictions
- [ ] Identify key features for claim mapping
- [ ] Conduct patent search (all relevant jurisdictions)
- [ ] Filter results (remove expired/unrelated)
- [ ] Map product features to independent claims
- [ ] Assess infringement risk for each patent
- [ ] Identify design-around options
- [ ] Calculate remaining patent term
- [ ] Assess validity of blocking patents
- [ ] Prepare risk matrix
- [ ] Document recommendations
- [ ] Set up monitoring plan
- [ ] Review with patent counsel
- [ ] Update file with final opinion
