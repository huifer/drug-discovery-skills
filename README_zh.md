# 💊 药物研发智能插件

[🇨🇳 中文版](README_zh.md) | [English](README.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version: 2.0.0](https://img.shields.io/badge/Version-2.0.0-blue.svg)](https://github.com/your-org/drug-discovery-skills)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-green.svg)](https://www.python.org/downloads/)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Plugin-orange.svg)](https://claude.ai/code)
[![Skills: 7](https://img.shields.io/badge/Skills-7-Red.svg)](https://github.com/your-org/drug-discovery-skills)

为 Claude Code 提供全面药物研发智能分析的插件，专注于靶点验证、竞争情报、文献分析、临床试验和药物研发决策支持。

## 🚀 快速开始

```bash
# 安装依赖
pip install -r .claude/skills/drug-discovery/requirements.txt

# 技能会被 Claude Code 自动识别
# 使用自然语言或斜杠命令即可开始使用
```

**使用示例：**
```
/target EGFR
/competitor KRAS 抑制剂
/pubmed "EGFR 耐药" --year 2023-2024
/clinical NCT04579393
```

📖 **[详细文档](.claude/skills/drug-discovery/README.md)**

## ✨ 核心功能

### 🎯 靶点分析
- **靶点档案** (`/target`) - 生成包含可药性评估、疾病关联、通路背景和竞争格局的综合档案
- **数据来源**: Open Targets、UniProt、ChEMBL、KEGG、Reactome

### 🏢 竞争情报
- **竞争格局** (`/competitor`) - 分析已批准药物、在研管线和企业产品组合
- **数据来源**: ChEMBL、ClinicalTrials.gov

### 📚 文献情报
- **文献检索** (`/pubmed`) - 自动化文献综述，包含总结和趋势分析
- **数据来源**: PubMed、bioRxiv

### 🏥 临床情报
- **临床试验** (`/clinical`) - 深度分析试验设计、入组情况、结果和竞争追踪
- **数据来源**: ClinicalTrials.gov

### 💊 化合物分析
- **化合物档案** (`/compound`) - 提供结构、性质和生物活性的全面化合物数据
- **数据来源**: ChEMBL、PubChem

### 📜 专利情报
- **专利检索** (`/patent`) - 专利全景分析和实施自由度（FTO）评估
- **数据来源**: USPTO、EPO

### 📊 市场分析
- **市场情报** (`/market`) - 流行病学、市场规模和商业机会评估
- **数据来源**: GBD、IHME

### 📄 报告生成
- **报告生成器** (`/report`) - 生成专业报告，包括靶点档案、竞争简报和立项决策分析
- **模板**: 靶点档案、竞争简报、决策分析、周报更新

## 📋 快速参考

| 技能 | 命令 | 描述 | 数据源 |
|------|------|------|--------|
| 靶点档案 | `/target` `/t` | 生成综合靶点档案 | Open Targets、UniProt、ChEMBL |
| 竞争格局 | `/competitor` `/comp` | 分析竞争格局 | ChEMBL、ClinicalTrials.gov |
| 文献检索 | `/pubmed` `/lit` | 检索和分析文献 | PubMed、bioRxiv |
| 临床情报 | `/clinical` `/ct` | 分析临床试验 | ClinicalTrials.gov |
| 化合物档案 | `/compound` `/cp` | 化合物数据和性质 | ChEMBL、PubChem |
| 专利检索 | `/patent` `/p` | 专利全景和FTO | USPTO、EPO |
| 市场分析 | `/market` `/epi` | 流行病学和市场规模 | GBD、IHME |
| 报告生成 | `/report` `/dossier` | 生成专业报告 | 自定义模板 |

## 👥 开发团队

**开发团队**: [WellAlly Tech](https://www.wellally.tech/)

为制药研究和药物研发智能分析提供创新 AI 解决方案。

## 🗄️ 数据来源

本插件集成 8+ 个主要药物研发数据库：

- **Open Targets** - 靶点验证和疾病关联
- **UniProt** - 蛋白质注释和功能
- **ChEMBL** - 生物活性分子和药物靶点
- **PubMed** - 生物医学文献
- **ClinicalTrials.gov** - 临床试验注册库
- **KEGG/Reactome** - 通路数据库
- **GBD/IHME** - 流行病学数据
- **USPTO/EPO** - 专利数据库

所有 API 均**公开访问**，无需身份验证。可选 API 密钥可提高速率限制。

## 📖 文档

- **[完整文档](.claude/skills/drug-discovery/README.md)** - 完整使用指南和示例
- **[API 参考](.claude/skills/drug-discovery/)** - 详细技能文档
- **[脚本示例](.claude/skills/drug-discovery/*/scripts/)** - 直接脚本使用

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE)

---

**为制药研究社区用 ❤️ 打造**
