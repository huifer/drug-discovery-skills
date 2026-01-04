# 💊 Drug Discovery Intelligence for Claude Code

[🇨🇳 中文版](README_zh.md) | [English](README.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version: 2.0.0](https://img.shields.io/badge/Version-2.0.0-blue.svg)](https://github.com/your-org/drug-discovery-skills)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-green.svg)](https://www.python.org/downloads/)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Plugin-orange.svg)](https://claude.ai/code)
[![Skills: 7](https://img.shields.io/badge/Skills-7-red.svg)](https://github.com/your-org/drug-discovery-skills)

A comprehensive pharmaceutical drug discovery intelligence plugin for Claude Code, providing specialized skills for target validation, competitive intelligence, literature analysis, clinical trials, and drug development decision-making.

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r .claude/skills/drug-discovery/requirements.txt

# Skills are automatically detected by Claude Code
# Start using with natural language or slash commands
```

**Example usage:**
```
/target EGFR
/competitor KRAS inhibitors
/pubmed "EGFR resistance" --year 2023-2024
/clinical NCT04579393
```

📖 **[Detailed Documentation](.claude/skills/drug-discovery/README.md)**

## ✨ Key Features

### 🎯 Target Analysis
- **Target Profile** (`/target`) - Comprehensive dossiers with druggability assessment, disease associations, pathway context, and competitive landscape
- **Data**: Open Targets, UniProt, ChEMBL, KEGG, Reactome

### 🏢 Competitive Intelligence
- **Competitor Landscape** (`/competitor`) - Analyze approved drugs, clinical pipeline, and company portfolios
- **Data**: ChEMBL, ClinicalTrials.gov

### 📚 Literature & Intelligence
- **Literature Search** (`/pubmed`) - Automated literature review with summarization and trend analysis
- **Data**: PubMed, bioRxiv

### 🏥 Clinical Intelligence
- **Clinical Trials** (`/clinical`) - Deep analysis of trial design, enrollment, outcomes, and competitive tracking
- **Data**: ClinicalTrials.gov

### 💊 Compound Analysis
- **Compound Profile** (`/compound`) - Comprehensive compound data with structure, properties, and bioactivity
- **Data**: ChEMBL, PubChem

### 📜 Patent Intelligence
- **Patent Search** (`/patent`) - Patent landscape analysis and Freedom-to-Operate (FTO) assessment
- **Data**: USPTO, EPO

### 📊 Market Analysis
- **Market Intelligence** (`/market`) - Epidemiology, market sizing, and commercial opportunity assessment
- **Data**: GBD, IHME

### 📄 Report Generation
- **Report Generator** (`/report`) - Professional reports including target dossiers, competitor briefs, and Go/No-Go analyses
- **Templates**: Target dossiers, competitor briefs, decision analyses, weekly updates

## 📋 Quick Reference

| Skill | Command | Description | Data Sources |
|-------|---------|-------------|--------------|
| Target Profile | `/target` `/t` | Generate comprehensive target dossiers | Open Targets, UniProt, ChEMBL |
| Competitor Landscape | `/competitor` `/comp` | Analyze competitive landscape | ChEMBL, ClinicalTrials.gov |
| Literature Search | `/pubmed` `/lit` | Search and analyze literature | PubMed, bioRxiv |
| Clinical Intelligence | `/clinical` `/ct` | Analyze clinical trials | ClinicalTrials.gov |
| Compound Profile | `/compound` `/cp` | Compound data and properties | ChEMBL, PubChem |
| Patent Search | `/patent` `/p` | Patent landscape and FTO | USPTO, EPO |
| Market Analysis | `/market` `/epi` | Epidemiology and market sizing | GBD, IHME |
| Report Generator | `/report` `/dossier` | Generate professional reports | Custom templates |

## 👥 Development Team

**Development Team**: [WellAlly Tech](https://www.wellally.tech/)

Delivering innovative AI-powered solutions for pharmaceutical research and drug discovery intelligence.

## 🗄️ Data Sources

This plugin integrates with 8+ major pharmaceutical databases:

- **Open Targets** - Target validation and disease associations
- **UniProt** - Protein annotation and function
- **ChEMBL** - Bioactive molecules and drug targets
- **PubMed** - Biomedical literature
- **ClinicalTrials.gov** - Clinical trial registry
- **KEGG/Reactome** - Pathway databases
- **GBD/IHME** - Epidemiology data
- **USPTO/EPO** - Patent databases

All APIs are **publicly accessible** with no required authentication. Optional API keys available for higher rate limits.

## 📖 Documentation

- **[Full Documentation](.claude/skills/drug-discovery/README.md)** - Complete usage guide and examples
- **[API References](.claude/skills/drug-discovery/)** - Detailed skill documentation
- **[Script Examples](.claude/skills/drug-discovery/*/scripts/)** - Direct script usage

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

---

**Built with ❤️ for the pharmaceutical research community**
