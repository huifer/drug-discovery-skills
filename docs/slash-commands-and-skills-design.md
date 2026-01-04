# 药物调研插件 - 斜杠命令与 Skill 设计

## 一、斜杠命令体系

### 1.1 靶点分析类 (Target Analysis)

| 命令 | 功能 | 触发示例 | 对应 Skill |
|------|------|----------|------------|
| `/target` | 靶点全景画像 | `/target EGFR` | target-profile |
| `/target-validate` | 靶点可药性验证 | `/target-validate EGFR` | target-validation |
| `/target-safety` | 靶点安全性评估 | `/target-safety EGFR` | target-safety |
| `/target-compete` | 靶点竞争格局 | `/target-compete EGFR` | target-competition |
| `/pathway` | 信号通路分析 | `/pathway MAPK` | pathway-analysis |
| `/biomarker` | 生物标志物发现 | `/biomarker lung cancer` | biomarker-discovery |

### 1.2 竞品分析类 (Competitive Intelligence)

| 命令 | 功能 | 触发示例 | 对应 Skill |
|------|------|----------|------------|
| `/competitor` | 竞品全景分析 | `/competitor EGFR inhibitors` | competitor-landscape |
| `/pipeline` | 研发管线追踪 | `/pipeline NSCLC` | pipeline-tracker |
| `/clinical` | 临床数据挖掘 | `/clinical NCT01234567` | clinical-intelligence |
| `/me-too` | Me-too 机会识别 | `/me-too EGFR TKI` | me-too-analysis |
| `/fic` | FIC 创新性评估 | `/fic KRAS G12C` | first-in-class |

### 1.3 化合物分析类 (Compound Analysis)

| 命令 | 功能 | 触发示例 | 对应 Skill |
|------|------|----------|------------|
| `/compound` | 化合物全景画像 | `/compound erlotinib` | compound-profile |
| `/structure` | 结构相似搜索 | `/structure CC1=CC=...` | structure-search |
| `/scaffold` | 骨架跳变分析 | `/scaffold quinazoline` | scaffold-analysis |
| `/sar` | 构效关系分析 | `/sar EGFR TKI` | sar-analysis |
| `/virtual` | 虚拟筛选 | `/virtual substrate.sdf` | virtual-screening |

### 1.4 文献情报类 (Literature & Intelligence)

| 命令 | 功能 | 触发示例 | 对应 Skill |
|------|------|----------|------------|
| `/pubmed` | 文献检索总结 | `/pubmed EGFR resistance` | literature-search |
| `/news` | 行业新闻追踪 | `/news ADC` | news-monitoring |
| `/conference` | 会议摘要跟踪 | `/conference ASCO 2024` | conference-tracker |
| `/preprint` | 早期科研探测 | `/preprint PROTAC` | science-scout |

### 1.5 专利与市场类 (Patent & Market)

| 命令 | 功能 | 触发示例 | 对应 Skill |
|------|------|----------|------------|
| `/patent` | 专利检索分析 | `/patent EGFR inhibitor` | patent-search |
| `/fto` | FTO 自由实施 | `/fto compound.sdf` | fto-analysis |
| `/patent-map` | 专利地图 | `/patent-map KRAS` | patent-landscape |
| `/market` | 市场规模预测 | `/market NSCLC China` | market-forecast |
| `/epi` | 流行病学分析 | `/epi lung cancer` | epidemiology |

### 1.6 ADMET 预测类

| 命令 | 功能 | 触发示例 | 对应 Skill |
|------|------|----------|------------|
| `/pk` | 药代动力学预测 | `/pk SMILES` | pk-prediction |
| `/tox` | 毒性预测 | `/tox compound.smi` | safety-prediction |
| `/dl` | 成药性评估 | `/dl CC1=CC=...` | drug-likeness |
| `/bbb` | 血脑屏障预测 | `/bbb SMILES` | bbb-prediction |

### 1.7 报告生成类 (Report Generation)

| 命令 | 功能 | 触发示例 | 对应 Skill |
|------|------|----------|------------|
| `/dossier` | 靶点档案报告 | `/dossier EGFR --format pdf` | target-dossier |
| `/brief` | 竞品简报 | `/brief EGFR inhibitors` | competitor-brief |
| `/gng` | Go/No-Go 决策 | `/gng project-name` | go-no-go |
| `/report` | 完整调研报告 | `/report --full` | full-analysis |

### 1.8 工作流类 (Workflow)

| 命令 | 功能 | 触发示例 | 对应 Skill |
|------|------|----------|------------|
| `/weekly` | 周报自动生成 | `/weekly --targets EGFR,KRAS` | weekly-update |
| `/alert` | 关键事件预警 | `/alert add EGFR trials` | alert-system |
| `/watch` | 持续监控 | `/watch competitor "Company X"` | workflow-monitor |

---

## 二、Skill 目录结构

```
.claude/
└── skills/
    └── drug-discovery/
        ├── plugin.json                    # 插件元数据
        │
        ├── target-profile/                # 靶点画像 [Phase 1]
        │   ├── SKILL.md
        │   ├── reference/
        │   │   ├── opentargets-api.md
        │   │   ├── uniprot-api.md
        │   │   └── data-schema.md
        │   └── scripts/
        │       └── fetch_target_data.py
        │
        ├── target-validation/             # 靶点验证
        │   ├── SKILL.md
        │   ├── reference/
        │   └── scripts/
        │
        ├── target-safety/                 # 靶点安全性
        │   ├── SKILL.md
        │   └── reference/
        │
        ├── target-competition/            # 靶点竞争
        │   ├── SKILL.md
        │   └── reference/
        │
        ├── competitor-landscape/          # 竞品全景 [Phase 1]
        │   ├── SKILL.md
        │   ├── reference/
        │   │   ├── chembl-api.md
        │   │   └── drugbank-fields.md
        │   └── scripts/
        │       └── fetch_compound_data.py
        │
        ├── pipeline-tracker/              # 管线追踪
        │   ├── SKILL.md
        │   └── reference/
        │
        ├── clinical-intelligence/         # 临床情报 [Phase 2]
        │   ├── SKILL.md
        │   ├── reference/
        │   │   ├── clinicaltrials-api.md
        │   │   └── trial-fields.md
        │   └── scripts/
        │       └── fetch_trial_data.py
        │
        ├── literature-search/             # 文献检索 [Phase 1]
        │   ├── SKILL.md
        │   ├── reference/
        │   │   ├── pubmed-api.md
        │   │   └── search-strategies.md
        │   └── scripts/
        │       └── pubmed_search.py
        │
        ├── patent-search/                 # 专利检索 [Phase 2]
        │   ├── SKILL.md
        │   └── reference/
        │
        ├── market-analysis/               # 市场分析 [Phase 2]
        │   ├── SKILL.md
        │   └── reference/
        │
        ├── report-generator/              # 报告生成 [Phase 1]
        │   ├── SKILL.md
        │   ├── templates/
        │   │   ├── target-dossier.md
        │   │   ├── competitor-brief.md
        │   │   └── go-no-go.md
        │   └── scripts/
        │       └── generate_report.py
        │
        └── shared/                        # 共享资源
            ├── schemas/                   # 数据结构定义
            └── utils/                     # 通用工具
```

---

## 三、Phase 1 MVP - 核心 Skill 设计

### 3.1 target-profile (靶点画像)

```yaml
---
name: target-profile
description: |
  Generate comprehensive target profiles including druggability assessment,
  disease associations, pathway context, and competitive landscape.
  Trigger: "analyze EGFR", "target dossier for KRAS", "target profile HER2"
category: Target Analysis
tags: [target, drug-discovery, dossier, validation]
version: 1.0.0
author: Drug Discovery Team
dependencies:
  - opentargets-rest-api
  - uniprot-rest-api
  - chembl-rest-api
---

# Target Profile Skill

Generate comprehensive target dossiers for drug discovery decision-making.

## Quick Start

```
/target EGFR
/target-profile KRAS G12C
Create a target dossier for HER2 including clinical trials
```

## What's Included

| Section | Description | Data Source |
|---------|-------------|-------------|
| Basic Info | Gene/protein name, class, location | UniProt |
| Druggability | Tractability scores, target class | Open Targets |
| Disease Associations | Associated diseases, evidence scores | Open Targets |
| Pathways | Signaling pathways, interactions | KEGG, Reactome |
| Competition | Existing drugs, pipeline | ChEMBL, DrugBank |
| Safety | Known safety concerns | Pharos, SIDER |

## Data Sources

| Source | API | Coverage |
|--------|-----|----------|
| Open Targets | `api.opentargets.org` | 20k+ targets |
| UniProt | `rest.uniprot.org` | 200M+ proteins |
| ChEMBL | `www.ebi.ac.uk/chembl/api` | 2.5M+ compounds |

## Output Structure

```markdown
# EGFR Target Profile

## Executive Summary
[One-page overview with key insights]

## 1. Target Overview
- Gene: EGFR
- Protein: Epidermal growth factor receptor
- Class: Receptor tyrosine kinase
- Location: Cell membrane

## 2. Druggability Assessment
- Tractability: High (Small molecule: 8.2/10)
- Target Development Level: Tclin
- Safety: Tier 2 (Moderate risk)

## 3. Disease Associations
| Disease | Association Score | Evidence |
|---------|------------------|----------|
| Lung adenocarcinoma | 0.95 | Genetic association |
| Glioblastoma | 0.87 | Somatic mutation |

[...]
```

## Examples

### Basic Profile
```
/target EGFR
```

### With Specific Focus
```
/target KRAS --focus safety
/target HER2 --focus competition
```

### Compare Multiple Targets
```
Compare targets EGFR, HER2, HER3 for NSCLC
```

## Requirements

None for basic use. For advanced features:
- `pip install requests` (for data fetching)

## Additional Resources

- [Open Targets API Reference](reference/opentargets-api.md)
- [Data Schema Definition](reference/data-schema.md)
- [Fetch Script Usage](reference/fetch-script.md)
```

### 3.2 competitor-landscape (竞品全景)

```yaml
---
name: competitor-landscape
description: |
  Analyze competitive landscape for drugs including clinical pipeline,
  mechanism of action, development status, and company profiles.
  Trigger: "competitor analysis for EGFR inhibitors", "who's developing KRAS drugs"
category: Competitive Intelligence
tags: [competitor, pipeline, landscape, drugs]
version: 1.0.0
---

# Competitor Landscape Skill

Comprehensive competitive intelligence for drug development decisions.

## Quick Start

```
/competitor EGFR inhibitors
/competitor-landscape KRAS G12C drugs
Compare all EGFR TKIs in clinical development
```

## What's Included

| Section | Description |
|---------|-------------|
| Market Overview | Approved drugs, pipeline count |
| Competitive Map | Company-by-portfolio breakdown |
| Mechanism Analysis | MOA classification, differentiation |
| Clinical Status | Phase distribution, readouts |
| Key Players | Company profiles, partnerships |

## Output Example

```markdown
# EGFR Inhibitors - Competitive Landscape

## Executive Summary
- **Approved**: 9 drugs (5 TKIs, 4 antibodies)
- **In Development**: 34 candidates (21 clinical)
- **Key Companies**: AstraZeneca, Roche, Boehringer

## 1. Approved Drugs
| Drug | Company | Year | Type |
|------|---------|------|------|
| Erlotinib | Astellas (OSI) | 2004 | TKI |
| Gefitinib | AstraZeneca | 2003 | TKI |
| Osimertinib | AstraZeneca | 2015 | 3rd-gen TKI |

[...]
```
```

### 3.3 literature-search (文献检索)

```yaml
---
name: literature-search
description: |
  Comprehensive literature search with automatic summarization,
  trend analysis, and key paper identification from PubMed and preprints.
  Trigger: "search PubMed for EGFR resistance", "literature on KRAS inhibitors"
category: Literature & Intelligence
tags: [literature, pubmed, papers, search]
version: 1.0.0
---

# Literature Search Skill

Search and analyze scientific literature for drug discovery insights.

## Quick Start

```
/pubmed EGFR resistance
/literature-search "KRAS G12C" --year 2023-2024
Find recent papers on PROTAC technology
```

## What's Included

| Feature | Description |
|---------|-------------|
| Smart Search | Automatic query optimization |
| Summarization | Key findings extraction |
| Trend Analysis | Publication trends over time |
| Key Papers | High-impact identification |
| Preprints | bioRxiv/arXiv integration |

## Output Structure

```markdown
# Literature Search: EGFR Resistance

## Summary
Found 847 papers (2020-2024). Key trends: 3rd-gen TKI resistance,
C797S mutation, combination therapies.

## Key Papers (Top 10)
1. **Osimertinib resistance mechanisms** (Nat Med, 2023)
   - Citation: 234
   - Finding: C797S mutation accounts for 40%...

[...]
```
```

### 3.4 report-generator (报告生成)

```yaml
---
name: report-generator
description: |
  Generate professional drug discovery reports including target dossiers,
  competitive briefs, and Go/No-Go decision summaries.
  Trigger: "generate report for EGFR project", "create Go/No-Go analysis"
category: Report Generation
tags: [report, dossier, decision, go-no-go]
version: 1.0.0
---

# Report Generator Skill

Generate professional drug discovery intelligence reports.

## Quick Start

```
/dossier EGFR --format pdf
/brief EGFR competitors --format ppt
/gng project-KRAS --full
/generate report --template competitor-brief
```

## Report Types

| Type | Description | Template |
|------|-------------|----------|
| Target Dossier | Comprehensive target analysis | `target-dossier.md` |
| Competitor Brief | Competitive intelligence summary | `competitor-brief.md` |
| Go/No-Go | Decision support with scoring | `go-no-go.md` |
| Weekly Update | Weekly intelligence summary | `weekly-update.md` |

## Go/No-Go Scoring

| Dimension | Weight | Criteria |
|-----------|--------|----------|
| Scientific Rationale | 25% | Target validation, disease linkage |
| Differentiation | 20% | Competitive advantage |
| Feasibility | 20% | Technical, developability |
| Commercial | 20% | Market, unmet need |
| IP/Safety | 15% | Patentability, risk |

## Output Formats

- **Markdown** - Default, fully formatted
- **PDF** - Professional report (via WeasyPrint)
- **PPT** - Slide deck (via python-pptx)
- **Excel** - Data tables
```

---

## 四、插件配置 (plugin.json)

```json
{
  "name": "drug-discovery",
  "version": "1.0.0",
  "description": "Comprehensive drug discovery and competitive intelligence skills",
  "author": "Drug Discovery Team",
  "license": "MIT",
  "homepage": "https://github.com/your-org/drug-discovery-skills",

  "categories": [
    "Target Analysis",
    "Competitive Intelligence",
    "Compound Analysis",
    "Literature Review",
    "Clinical Intelligence",
    "Market Analysis",
    "Patent Analysis",
    "ADMET Prediction",
    "Report Generation"
  ],

  "skills": [
    {
      "name": "target-profile",
      "description": "Generate comprehensive target profiles with druggability, disease associations, and competitive landscape",
      "category": "Target Analysis",
      "entry": "drug-discovery/target-profile/SKILL.md",
      "commands": ["/target", "/target-profile"]
    },
    {
      "name": "target-validation",
      "description": "Assess target druggability, disease association strength, and validation evidence",
      "category": "Target Analysis",
      "entry": "drug-discovery/target-validation/SKILL.md",
      "commands": ["/target-validate"]
    },
    {
      "name": "target-safety",
      "description": "Evaluate target safety including known toxicities and off-target concerns",
      "category": "Target Analysis",
      "entry": "drug-discovery/target-safety/SKILL.md",
      "commands": ["/target-safety"]
    },
    {
      "name": "competitor-landscape",
      "description": "Analyze competitive landscape including approved drugs, pipeline, and company portfolios",
      "category": "Competitive Intelligence",
      "entry": "drug-discovery/competitor-landscape/SKILL.md",
      "commands": ["/competitor", "/competitor-landscape"]
    },
    {
      "name": "pipeline-tracker",
      "description": "Track global drug development pipeline by disease, target, or mechanism",
      "category": "Competitive Intelligence",
      "entry": "drug-discovery/pipeline-tracker/SKILL.md",
      "commands": ["/pipeline"]
    },
    {
      "name": "clinical-intelligence",
      "description": "Deep analysis of clinical trials including design, enrollment, and outcomes",
      "category": "Clinical Intelligence",
      "entry": "drug-discovery/clinical-intelligence/SKILL.md",
      "commands": ["/clinical", "/clinical-intelligence"]
    },
    {
      "name": "literature-search",
      "description": "Comprehensive literature search with summarization and trend analysis",
      "category": "Literature & Intelligence",
      "entry": "drug-discovery/literature-search/SKILL.md",
      "commands": ["/pubmed", "/literature-search"]
    },
    {
      "name": "compound-profile",
      "description": "Generate comprehensive compound profiles including structure, properties, and bioactivity",
      "category": "Compound Analysis",
      "entry": "drug-discovery/compound-profile/SKILL.md",
      "commands": ["/compound"]
    },
    {
      "name": "patent-search",
      "description": "Search and analyze patents including FTO analysis and landscape mapping",
      "category": "Patent Analysis",
      "entry": "drug-discovery/patent-search/SKILL.md",
      "commands": ["/patent", "/fto", "/patent-map"]
    },
    {
      "name": "market-analysis",
      "description": "Market sizing, epidemiology, and commercial opportunity assessment",
      "category": "Market Analysis",
      "entry": "drug-discovery/market-analysis/SKILL.md",
      "commands": ["/market", "/epi"]
    },
    {
      "name": "report-generator",
      "description": "Generate professional reports including dossiers, briefs, and decision analyses",
      "category": "Report Generation",
      "entry": "drug-discovery/report-generator/SKILL.md",
      "commands": ["/dossier", "/brief", "/gng", "/report"]
    }
  ],

  "databases": [
    {
      "name": "opentargets",
      "type": "rest",
      "endpoint": "https://api.opentargets.org/v3/platform",
      "auth_required": false,
      "docs": "https://platform.opentargets.org/documentation/api"
    },
    {
      "name": "uniprot",
      "type": "rest",
      "endpoint": "https://rest.uniprot.org",
      "auth_required": false,
      "docs": "https://www.uniprot.org/help/api"
    },
    {
      "name": "chembl",
      "type": "rest",
      "endpoint": "https://www.ebi.ac.uk/chembl/api/data",
      "auth_required": false,
      "docs": "https://www.ebi.ac.uk/chembl/api"
    },
    {
      "name": "pubmed",
      "type": "rest",
      "endpoint": "https://eutils.ncbi.nlm.nih.gov/entrez/eutils",
      "auth_required": false,
      "docs": "https://www.ncbi.nlm.nih.gov/books/NBK25501/"
    },
    {
      "name": "clinicaltrials",
      "type": "rest",
      "endpoint": "https://clinicaltrials.gov/api/query",
      "auth_required": false,
      "docs": "https://clinicaltrials.gov/api/v2/"
    }
  ],

  "templates": {
    "target-dossier": "report-generator/templates/target-dossier.md",
    "competitor-brief": "report-generator/templates/competitor-brief.md",
    "go-no-go": "report-generator/templates/go-no-go.md",
    "weekly-update": "report-generator/templates/weekly-update.md"
  }
}
```

---

## 五、实现路线图

### Phase 1: MVP (3-4 周)

**Week 1-2: 基础框架**
- [ ] 创建目录结构
- [ ] 实现 target-profile skill
- [ ] 实现 literature-search skill
- [ ] 数据获取脚本

**Week 3-4: 核心功能**
- [ ] 实现 competitor-landscape skill
- [ ] 实现 report-generator skill
- [ ] 模板系统
- [ ] 基础测试

### Phase 2: 扩展 (4-6 周)

**Week 5-7: 数据源扩展**
- [ ] clinical-intelligence skill
- [ ] compound-profile skill
- [ ] patent-search skill
- [ ] 更多数据源集成

**Week 8-10: 高级功能**
- [ ] market-analysis skill
- [ ] 工作流编排
- [ ] 预警系统
- [ ] 性能优化

### Phase 3: 完善 (持续)

- [ ] 更多 ADMET 预测技能
- [ ] 机器学习增强
- [ ] 可视化输出
- [ ] 用户反馈迭代

---

## 六、命令别名设计

为了提高易用性，为常用命令设置短别名：

| 完整命令 | 短别名 | 说明 |
|----------|--------|------|
| `/target` | `/t` | 靶点画像 |
| `/competitor` | `/comp` | 竞品分析 |
| `/literature-search` | `/lit` | 文献检索 |
| `/clinical` | `/ct` | 临床试验 |
| `/pipeline` | `/pipe` | 研发管线 |
| `/patent` | `/p` | 专利检索 |
| `/report` | `/r` | 报告生成 |

---

## 七、交互设计示例

### 对话 1: 靶点分析

```
User: /target EGFR

Claude: I'll generate a comprehensive target profile for EGFR...
[Fetching data from Open Targets, UniProt, ChEMBL...]

# EGFR Target Profile

## Executive Summary
EGFR is a high-tractability receptor tyrosine kinase with strong validation
in NSCLC. 9 drugs approved, 34 in development. Key opportunity: resistance
mechanisms.

## Quick Stats
- Tractability: 8.2/10 (Small molecule)
- Disease Associations: 142 diseases
- Approved Drugs: 9
- Pipeline: 34 candidates

[Full report continues...]

Would you like me to:
1. Deep dive into competitive landscape
2. Analyze resistance mechanisms
3. Generate a Go/No-Go assessment
```

### 对话 2: 竞品分析

```
User: /competitor 3rd gen EGFR TKIs

Claude: Analyzing 3rd generation EGFR TKI landscape...

# 3rd Gen EGFR TKI - Competitive Landscape

## Market Overview
| Drug | Company | Status | Launch |
|------|---------|--------|--------|
| Osimertinib | AstraZeneca | Approved | 2015 |
| Almonertinib | BeiGene | Approved (China) | 2020 |
| Furmonertinib | Shanghai Pharma | Approved (China) | 2020 |
| ... | ... | ... | ... |

## Key Differentiation Points
1. Efficacy: Similar PFS (~18-20 months)
2. CNS penetration: Osimertinib leads
3. Resistance patterns: C797S mutation

[Detailed analysis...]

Shall I create a competitive brief slide deck?
```

---

## 八、配置文件示例

### 8.1 用户配置 (.drug-discovery/config.yaml)

```yaml
# Drug Discovery Skills Configuration

preferences:
  default_output_format: markdown
  include_plots: true
  max_results: 50
  date_range: "5y"

data_sources:
  opentargets:
    enabled: true
    api_key: null  # Public API

  chembl:
    enabled: true

  pubmed:
    enabled: true
    max_papers: 100

alerts:
  enabled: true
  email: null
  webhook: null

reports:
  output_dir: "./reports"
  template_dir: "./templates"
  auto_format: true
```
