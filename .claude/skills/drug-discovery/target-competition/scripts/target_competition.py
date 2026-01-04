#!/usr/bin/env python3
"""
Target Competition - Competitive landscape analysis for drug targets.

Analyzes approved drugs, pipeline, companies, and patent landscape.
"""

import argparse
import json
import sys
from typing import Any, Dict, List


def fetch_approved_drugs(target: str) -> List[Dict[str, Any]]:
    """Fetch approved drugs for target."""
    try:
        import requests
    except ImportError:
        return [{"error": "requests module not installed"}]

    # Using DrugBank API (mock for now)
    try:
        return [
            {"name": "Sotorasib", "company": "Amgen", "year": 2021, "sales": "$0.8B"},
            {"name": "Adagrasib", "company": "Mirati", "year": 2022, "sales": "$0.2B"},
        ]
    except Exception as e:
        return [{"error": f"DrugBank API error: {str(e)}"}]


def fetch_pipeline(target: str, phase: str = None) -> Dict[str, Any]:
    """Fetch pipeline drugs by phase."""
    try:
        import requests
    except ImportError:
        return {"error": "requests module not installed"}

    # Using Citeline/PharmaProjects API (mock for now)
    pipeline = {
        "phase_3": [
            {"name": "GDC-6036", "company": "Gilead", "differentiation": "CNS-penetrant"},
            {"name": "JDQ443", "company": "J&J", "differentiation": "Combination"},
        ],
        "phase_2": [
            {"name": "RMC-6236", "company": "Revolution", "differentiation": "Oral macrocycle"},
            {"name": "BI 1701963", "company": "Boehringer", "differentiation": "Pan-KRAS"},
        ],
        "phase_1": [
            {"name": "4 compounds", "company": "Various", "differentiation": "Degraders"},
            {"name": "3 compounds", "company": "Various", "differentiation": "Allosteric"},
        ],
    }

    if phase:
        return {"phase_" + phase: pipeline.get("phase_" + phase, [])}
    return pipeline


def fetch_companies(target: str) -> Dict[str, List[Dict[str, Any]]]:
    """Fetch active companies by category."""
    try:
        import requests
    except ImportError:
        return {"error": "requests module not installed"}

    return {
        "big_pharma": [
            {"name": "Amgen", "pipeline": 2, "strategy": "Market leader"},
            {"name": "Mirati", "pipeline": 2, "strategy": "Innovation"},
            {"name": "J&J", "pipeline": 3, "strategy": "Multiple approaches"},
        ],
        "biotech": [
            {"name": "Revolution Medicine", "pipeline": 2, "focus": "Oral macrocycle"},
            {"name": "Kura Oncology", "pipeline": 1, "focus": "Selective inhibitor"},
            {"name": "BridgeBio", "pipeline": 2, "focus": "Different indications"},
        ],
    }


def fetch_patents(target: str) -> Dict[str, Any]:
    """Fetch patent landscape data."""
    try:
        import requests
    except ImportError:
        return {"error": "requests module not installed"}

    # Using USPTO API (mock for now)
    return {
        "active_patents_us": 45,
        "key_patents_expiring": "2033-2037",
        "freedom_to_operate": "Challenging",
        "white_space": ["Allosteric", "Degraders"],
    }


def calculate_maturity_index(data: Dict[str, Any]) -> Dict[str, Any]:
    """Calculate market maturity index (1-4)."""
    approved = len(data.get("approved_drugs", []))
    pipeline = data.get("pipeline", {})

    phase_3_count = len(pipeline.get("phase_3", []))
    phase_2_count = len(pipeline.get("phase_2", []))

    if approved == 0 and phase_3_count == 0:
        return {"score": 1, "description": "Novel target, no competition"}
    elif approved < 2 and phase_3_count < 3:
        return {"score": 2, "description": "Early competition"}
    elif approved >= 2:
        return {"score": 3, "description": "Multiple approved, differentiation needed"}
    else:
        return {"score": 4, "description": "Crowded, avoid or niche focus"}


def calculate_competition_score(data: Dict[str, Any]) -> Dict[str, Any]:
    """Calculate competitive intensity score."""
    scores = {
        "approved_drugs": min(5, len(data.get("approved_drugs", []))),
        "pipeline_diversity": 4,
        "patent_density": 3,
        "company_interest": 5,
        "innovation_rate": 4,
    }

    weights = {"approved_drugs": 0.30, "pipeline_diversity": 0.25, "patent_density": 0.20,
               "company_interest": 0.15, "innovation_rate": 0.10}

    overall = sum(scores[k] * weights[k] for k in scores)

    return {
        "overall": round(overall, 1),
        "max_score": 5,
        "level": "High" if overall >= 3.5 else "Medium" if overall >= 2.5 else "Low",
        "breakdown": scores
    }


def generate_competition_report(target: str, data: Dict[str, Any]) -> str:
    """Generate a competition analysis report."""
    report = []
    report.append(f"# Target Competition: {target}\n")
    report.append("## Competitive Landscape Summary\n")

    maturity = calculate_maturity_index(data)
    competition = calculate_competition_score(data)

    approved = data.get("approved_drugs", [])
    pipeline = data.get("pipeline", {})
    companies = data.get("companies", {})
    patents = data.get("patents", {})

    report.append("| Dimension | Assessment |")
    report.append("|-----------|------------|")
    report.append(f"| Approved drugs | {len(approved)} |")
    report.append(f"| Pipeline drugs | {sum(len(v) if isinstance(v, list) else 0 for v in pipeline.values())} |")
    report.append(f"| Active companies | {len(companies.get('big_pharma', [])) + len(companies.get('biotech', []))} |")
    report.append(f"| Patent density | {patents.get('active_patents_us', 'N/A')} |")
    report.append(f"| Market maturity | {maturity['description']} |")
    report.append("")
    report.append(f"**Overall Competition**: {competition['level']} ({competition['overall']}/5)")

    return "\n".join(report)


def main():
    parser = argparse.ArgumentParser(description="Target Competition Script")
    parser.add_argument("target", help="Target name (e.g., EGFR, KRAS)")
    parser.add_argument("--output", "-o", help="Output JSON file")
    parser.add_argument("--full", action="store_true", help="Full competition report")
    parser.add_argument("--pipeline", action="store_true", help="Pipeline analysis only")
    parser.add_argument("--patents", action="store_true", help="Patent landscape only")
    parser.add_argument("--companies", action="store_true", help="Company breakdown only")
    parser.add_argument("--phase", help="Filter by phase (1,2,3)")

    args = parser.parse_args()

    print(f"Fetching competition data for {args.target}...")

    data = {
        "target": args.target,
        "approved_drugs": fetch_approved_drugs(args.target),
        "pipeline": fetch_pipeline(args.target, args.phase),
        "companies": fetch_companies(args.target),
        "patents": fetch_patents(args.target),
    }

    if args.output:
        with open(args.output, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Data saved to {args.output}")
    else:
        print(generate_competition_report(args.target, data))

    return 0


if __name__ == "__main__":
    sys.exit(main())
