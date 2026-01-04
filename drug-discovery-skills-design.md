# 药物调研 Skill 集合 - 完整设计文档


## 一、Skill 分类体系 (12 大类，共 45+ Skills)

### 1. 靶点分析 (Target Analysis) - 6 Skills

| Skill | 功能描述 | 数据源 |
|-------|----------|--------|
| `target-validation` | 靶点可药性评估、疾病关联分析 | Open Targets, Pharos |
| `target-profile` | 靶点全景画像（机制、通路、安全性） | UniProt, KEGG, Reactome |
| `target-competition` | 靶点竞争格局分析 | ChEMBL, DrugBank |
| `target-safety` | 靶点安全性评估（副作用、毒性） | SIDER, Off-Target |
| `biomarker-discovery` | 生物标志物发现 | Biomarkers.org, GEO |
| `pathway-analysis` | 信号通路分析 | KEGG, Reactome, WikiPathways |

### 2. 文献与情报 (Literature & Intelligence) - 5 Skills

| Skill | 功能描述 | 数据源 |
|-------|----------|--------|
| `literature-search` | 全面文献检索与总结 | PubMed, bioRxiv, Embase |
| `news-monitoring` | 行业新闻与研发动态追踪 | Fierce Biotech, Endpoints |
| `conference-tracker` | 学术会议摘要跟踪 | ASCO, ESMO, AACR |
| `science-scout` | 早期科研发现探测 | preprints, arXiv, bioRxiv |
| `expert-network` | KOL 专家网络分析 | LinkedIn, PubMed |

### 3. 竞品分析 (Competitive Intelligence) - 6 Skills

| Skill | 功能描述 | 数据源 |
|-------|----------|--------|
| `competitor-landscape` | 竞品全景图谱 | DrugBank, PharmaProjects |
| `pipeline-tracker` | 全球研发管线追踪 | Citeline, Adis Insight |
| `clinical-intelligence` | 临床数据深度挖掘 | ClinicalTrials.gov |
| `me-too-analysis` | Me-too/Fast-follow 机会识别 | 自研算法 |
| `first-in-class` | FIC 创新性评估 | Patents, Literature |
| `biosimilar-analysis` | 生物类似药竞争分析 | FDA/EMA 数据 |

### 4. 化合物分析 (Compound Analysis) - 6 Skills

| Skill | 功能描述 | 技术栈 |
|-------|----------|--------|
| `structure-search` | 结构相似性检索 | RDKit, ChemAxon |
| `scaffold-analysis` | 骨架跳变 (Scaffold Hopping) | RDKit |
| `sar-analysis` | 构效关系分析 | ChEMBL, BindingDB |
| `compound-profile` | 化合物全景画像 | PubChem, ChEMBL |
| `virtual-screening` | 虚拟筛选 | AutoDock Vina, DiffDock |
| `ip-landscape` | 化合物专利地图 | USPTO, WIPO |

### 5. ADMET 预测 (ADMET Prediction) - 4 Skills

| Skill | 功能描述 | 技术栈 |
|-------|----------|--------|
| `pk-prediction` | 药代动力学预测 | DeepChem, ADMETlab |
| `safety-prediction` | 毒性预测 | ProTox-II, DILI |
| `drug-likeness` | 成药性评估 | Lipinski, PAINS |
| `bbb-prediction` | 血脑屏障渗透性 | 自研模型 |

### 6. 临床分析 (Clinical Analysis) - 4 Skills

| Skill | 功能描述 | 数据源 |
|-------|----------|--------|
| `trial-design` | 临床试验方案分析 | ClinicalTrials.gov |
| `trial-recruitment` | 入组速度与竞争分析 | 临床试验注册数据 |
| `endpoint-analysis` | 终点指标与替代标志物 | FDA/EMA 指导原则 |
| `real-world-evidence` | 真实世界证据 | 实际诊疗数据 |

### 7. 市场与商业 (Market & Commercial) - 5 Skills

| Skill | 功能描述 | 数据源 |
|-------|----------|--------|
| `epidemiology` | 流行病学与患者人群 | GBD, IHME |
| `market-forecast` | 市场规模预测 | Evaluate, IQVIA |
| `pricing-analysis` | 定价与报销分析 | 各国医保数据 |
| `access-analysis` | 市场准入策略 | HTA 机构数据 |
| `value-proposition` | 价值主张分析 | 自研框架 |

### 8. 专利与 IP (Patent & IP) - 3 Skills

| Skill | 功能描述 | 数据源 |
|-------|----------|--------|
| `patent-search` | 专利检索与分析 | USPTO, EPO, WIPO |
| `fto-analysis` | 自由实施 (FTO) 分析 | 专利数据库 |
| `patent-landscape` | 专利地图与空白点 | PatSnap, Derwent |

### 9. 投资与交易 (Investment & Deals) - 3 Skills

| Skill | 功能描述 | 数据源 |
|-------|----------|--------|
| `deal-tracker` | BD 交易追踪 | 公司公告, SEC |
| `investment-flow` | 投融资动态 | Crunchbase, PitchBook |
| `valuation` | 估值与交易结构分析 | 公开交易数据 |

### 10. 合规与法规 (Regulatory) - 2 Skills

| Skill | 功能描述 | 数据源 |
|-------|----------|--------|
| `fda-tracker` | FDA 审批动态 | FDA.gov |
| `regulatory-pathway` | 监管路径分析 | FDA/EMA/NMPA |

### 11. 报告生成 (Report Generation) - 3 Skills

| Skill | 功能描述 | 输出格式 |
|-------|----------|----------|
| `target-dossier` | 靶点档案报告 | PDF/Markdown |
| `competitor-brief` | 竞品简报 | PPT/One-pager |
| `go-no-go` | Go/No-Go 决策报告 | 综合评分卡 |

### 12. 工作流编排 (Workflow) - 自动化流程

| Skill | 功能描述 |
|-------|----------|
| `full-analysis` | 一键完成完整调研 |
| `weekly-update` | 周报自动生成 |
| `alert-system` | 关键事件预警 |

---

## 二、SKILL.md 模板规范

每个 Skill 目录包含：
```
skill-name/
├── SKILL.md              # 技能文档（必需）
├── references/           # API 参考文档
├── scripts/              # 示例脚本
└── templates/            # 输出模板
```

### SKILL.md 结构

```markdown
---
name: target-validation
description: "评估靶点的可药性、疾病关联、竞争格局和安全性..."
license: MIT
metadata:
  skill-author: Your Name
  version: 1.0.0
  category: Target Analysis
  tags: [target, drug-discovery, validation]
  dependencies:
    - opentargets-database
    - uniprot-database
    - chembl-database
---

# Target Validation Skill

## Overview
[技能概述，1-2段]

## Capabilities
### 1. Druggability Assessment
[功能1说明 + 代码示例]

### 2. Disease Association
[功能2说明 + 代码示例]

## Data Sources
| Source | Coverage | API |
|--------|----------|-----|
| Open Targets | 20k+ targets | REST API |

## Example Workflow
```python
# 完整工作流示例
```

## Best Practices
[最佳实践]

## Common Pitfalls
[常见陷阱]
```

---

## 三、插件配置

### .claude-plugin/plugin.json

```json
{
  "name": "drug-discovery-skills",
  "version": "1.0.0",
  "description": "Comprehensive drug discovery and competitive intelligence skills for Claude",
  "author": "Your Team",
  "license": "MIT",
  "skills": [
    {
      "name": "target-validation",
      "description": "Target druggability and disease association analysis",
      "category": "Target Analysis",
      "entry": "drug-skills/target-validation/SKILL.md"
    }
    // ... 其他 skills
  ],
  "databases": [
    {
      "name": "opentargets",
      "type": "rest",
      "endpoint": "https://api.opentargets.org/v3/platform",
      "auth_required": false
    }
    // ... 其他数据库
  ]
}
```

---

## 四、命令设计

### 斜杠命令 (/ Commands)

```bash
# 靶点相关
/target               # 靶点全景分析
/target-validate      # 靶点验证
/target-safety        # 靶点安全性

# 竞品相关
/competitor           # 竞品分析
/pipeline             # 研发管线
/clinical             # 临床数据

# 化合物相关
/compound             # 化合物画像
/structure            # 结构搜索
/sar                  # 构效关系

# 综合分析
/full-report          # 完整调研报告
/weekly               # 周报更新
/alert                # 设置预警

# 专利与市场
/patent               # 专利检索
/market               # 市场分析
/deal                 # 交易追踪
```

---

## 五、实现优先级

### Phase 1: MVP (最小可行产品) - 3-4 周
1. `target-profile` - 靶点画像
2. `competitor-landscape` - 竞品全景
3. `literature-search` - 文献检索
4. `report-generator` - 报告生成

### Phase 2: 核心功能 - 4-6 周
5. `compound-profile` - 化合物画像
6. `clinical-intelligence` - 临床情报
7. `patent-search` - 专利检索
8. `market-analysis` - 市场分析

### Phase 3: 高级功能 - 6-8 周
9. `virtual-screening` - 虚拟筛选
10. `admet-prediction` - ADMET 预测
11. `deal-tracker` - 交易追踪
12. `alert-system` - 预警系统

---

## 六、技术栈建议

| 组件 | 技术选择 |
|------|----------|
| 插件框架 | Claude Skills MCP |
| 数据获取 | Python + requests |
| 化学信息学 | RDKit, ChemAxon |
| 数据存储 | SQLite/PostgreSQL |
| 报告生成 | Jinja2 + Markdown/WeasyPrint |
| 调度任务 | APScheduler |

---

## 七、数据源清单

| 类别 | 数据源 | API |
|------|--------|-----|
| 靶点 | Open Targets | ✅ |
| 靶点 | Pharos (Illuminating the Druggable Genome) | ✅ |
| 化合物 | PubChem | ✅ |
| 化合物 | ChEMBL | ✅ |
| 化合物 | DrugBank | ❌ (商业) |
| 临床 | ClinicalTrials.gov | ✅ |
| 临床 | Citeline | ❌ (商业) |
| 专利 | USPTO | ✅ |
| 专利 | EPO | ✅ |
| 文献 | PubMed | ✅ |
| 文献 | EMBASE | ❌ (商业) |
| 市场 | IQVIA | ❌ (商业) |
| 交易 | BioCentury | ❌ (商业) |


