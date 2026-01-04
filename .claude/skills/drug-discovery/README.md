# Drug Discovery Skills - Phase 1 MVP

Drug discovery and competitive intelligence skills for Claude Code.

## Overview

This plugin provides specialized skills for pharmaceutical research including target validation, competitive intelligence, literature search, and report generation.

## Installation

```bash
# Install Python dependencies
pip install -r requirements.txt

# Skills will be automatically detected by Claude Code
```

## Available Skills

### 1. Target Profile (`/target`)

Generate comprehensive target dossiers with druggability assessment.

```
/target EGFR
/target-profile KRAS G12C
```

**Data Sources:** Open Targets, UniProt, ChEMBL, KEGG

### 2. Competitor Landscape (`/competitor`)

Analyze competitive landscape and drug development pipeline.

```
/competitor EGFR inhibitors
/competitor-landscape KRAS G12C drugs
```

**Data Sources:** ChEMBL, ClinicalTrials.gov

### 3. Literature Search (`/pubmed`)

Search and analyze scientific literature.

```
/pubmed EGFR resistance
/literature-search "KRAS G12C" --year 2023-2024
```

**Data Sources:** PubMed, bioRxiv

### 4. Report Generator (`/report`)

Generate professional drug discovery reports.

```
/dossier EGFR
/brief EGFR competitors
/gng project-KRAS
/weekly --targets EGFR,KRAS
```

## Running Scripts Directly

### Target Data Fetcher

```bash
# Basic fetch
python .claude/skills/drug-discovery/target-profile/scripts/fetch_target_data.py EGFR

# With all sources
python .claude/skills/drug-discovery/target-profile/scripts/fetch_target_data.py EGFR --uniprot --chembl -o data.json

# Summary output
python .claude/skills/drug-discovery/target-profile/scripts/fetch_target_data.py EGFR --format summary
```

### Competitor Data Fetcher

```bash
# Basic fetch
python .claude/skills/drug-discovery/competitor-landscape/scripts/fetch_competitor_data.py "EGFR inhibitors"

# With clinical trials
python .claude/skills/drug-discovery/competitor-landscape/scripts/fetch_competitor_data.py KRAS --clinical-trials -o data.json
```

### Literature Search

```bash
# Basic search
python .claude/skills/drug-discovery/literature-search/scripts/pubmed_search.py "EGFR resistance"

# With date range
python .claude/skills/drug-discovery/literature-search/scripts/pubmed_search.py "KRAS G12C" --start 2023-01-01 --end 2024-12-31

# Trend analysis
python .claude/skills/drug-discovery/literature-search/scripts/pubmed_search.py PROTAC --trend --years 5
```

### Report Generation

```bash
# Target dossier
python .claude/skills/drug-discovery/report-generator/scripts/generate_report.py dossier EGFR

# Competitor brief
python .claude/skills/drug-discovery/report-generator/scripts/generate_report.py brief "EGFR inhibitors"

# Go/No-Go analysis
python .claude/skills/drug-discovery/report-generator/scripts/generate_report.py gng project-KRAS
```

## Data Sources

| Source | API | Auth Required |
|--------|-----|---------------|
| Open Targets | api.opentargets.org | No |
| UniProt | rest.uniprot.org | No |
| ChEMBL | ebi.ac.uk/chembl | No |
| PubMed | eutils.ncbi.nlm.nih.gov | No (API key recommended) |
| ClinicalTrials.gov | clinicaltrials.gov/api | No |
| KEGG | rest.kegg.jp | No |

## Directory Structure

```
drug-discovery/
├── plugin.json                    # Plugin metadata
├── requirements.txt               # Python dependencies
├── README.md                      # This file
│
├── target-profile/                # Target analysis skill
│   ├── SKILL.md                   # Main skill file
│   ├── reference/                 # API documentation
│   │   ├── opentargets-api.md
│   │   └── data-schema.md
│   └── scripts/
│       └── fetch_target_data.py   # Data fetcher
│
├── competitor-landscape/          # Competitive intelligence
│   ├── SKILL.md
│   └── scripts/
│       └── fetch_competitor_data.py
│
├── literature-search/             # Literature search
│   ├── SKILL.md
│   ├── reference/
│   │   ├── pubmed-api.md
│   │   └── search-strategies.md
│   └── scripts/
│       └── pubmed_search.py
│
├── report-generator/              # Report generation
│   ├── SKILL.md
│   ├── templates/                 # Report templates
│   │   ├── target-dossier.md
│   │   ├── competitor-brief.md
│   │   ├── go-no-go.md
│   │   └── weekly-update.md
│   └── scripts/
│       └── generate_report.py
│
└── shared/                        # Shared utilities
    └── utils.py
```

## API Keys (Optional)

For higher rate limits, you can set these environment variables:

```bash
# NCBI API Key (for PubMed) - increases rate limit from 3 to 10 req/sec
export NCBI_API_KEY="your_key_here"

# Get your key at: https://www.ncbi.nlm.nih.gov/account/
```

## Common Issues

### Import Errors

If you get import errors when running scripts:

```bash
# Make sure you're in the project root
cd /path/to/cc-shengwu

# Install dependencies
pip install requests pandas
```

### Rate Limiting

Scripts include built-in rate limiting. For PubMed, consider getting an API key.

### Data Not Found

- Use official gene symbols (e.g., `EGFR` not `egfr`)
- Check spelling of drug names
- Try alternative names (e.g., `HER2` for `ERBB2`)

## Development Roadmap

### Phase 1 (Current) - MVP
- [x] Target profile
- [x] Competitor landscape
- [x] Literature search
- [x] Report generation

### Phase 2 - Core Features
- [ ] Clinical intelligence
- [ ] Compound profile
- [ ] Patent search
- [ ] Market analysis

### Phase 3 - Advanced
- [ ] ADMET prediction
- [ ] Virtual screening
- [ ] Alert system
- [ ] Workflow automation

## License

MIT License - See LICENSE file for details
