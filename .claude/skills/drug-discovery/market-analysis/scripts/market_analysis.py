#!/usr/bin/env python3
"""
Market analysis and epidemiology data for drug discovery.

Usage:
    python market_analysis.py --condition "NSCLC" --target "EGFR"
    python market_analysis.py --epi "lung cancer" --country China
    python market_analysis.py --forecast "EGFR inhibitors" --years 10
"""

import argparse
import json
import sys
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List
import requests


class MarketAnalyzer:
    """Analyze market size and epidemiology for drug development."""

    def __init__(self):
        self.results = {
            "analysis_type": None,
            "data": {},
            "timestamp": datetime.now().isoformat()
        }

    # GBD study data (sample for demonstration)
    # In production, use GBD API: http://ghdx.healthdata.org/
    self.GBD_DATA = {
        "lung_cancer": {
            "incidence_2024": 2200000,
            "prevalence_2024": 3800000,
            "deaths_2024": 1800000,
            "egfr_mutation_rate": 0.17
        },
        "colorectal_cancer": {
            "incidence_2024": 1950000,
            "prevalence_2024": 5700000,
            "deaths_2024": 900000
        },
        "breast_cancer": {
            "incidence_2024": 2300000,
            "prevalence_2024": 7800000,
            "deaths_2024": 670000
        },
        "prostate_cancer": {
            "incidence_2024": 1400000,
            "prevalence_2024": 4100000,
            "deaths_2024": 390000
        }
    }

    # Regional distribution (percentages)
    self.REGIONAL_DISTRIBUTION = {
        "China": 0.39,
        "Europe": 0.23,
        "United States": 0.11,
        "Japan": 0.06,
        "Other Asia": 0.15,
        "Other": 0.06
    }

    def analyze_epidemiology(self, condition: str, country: Optional[str] = None) -> Dict[str, Any]:
        """Analyze epidemiology data."""
        try:
            print(f"Analyzing epidemiology for: {condition}")

            # Normalize condition name
            condition_key = self._normalize_condition(condition)

            # Get base epidemiology
            base_data = self.GBD_DATA.get(condition_key, {})

            if not base_data:
                print(f"⚠ No data found for '{condition}', using estimates")
                base_data = {
                    "incidence_2024": 500000,
                    "prevalence_2024": 1000000,
                    "deaths_2024": 200000
                }

            # Calculate treatable population
            incidence = base_data.get("incidence_2024", 0)
            prevalence = base_data.get("prevalence_2024", 0)

            # Apply regional filters if specified
            regional_multiplier = 1.0
            if country:
                regional_multiplier = self._get_regional_multiplier(country)

            # Calculate patient funnel
            funnel = self._calculate_patient_funnel(incidence, regional_multiplier)

            result = {
                "condition": condition,
                "country": country or "Global",
                "year": 2024,
                "epidemiology": {
                    "incidence": int(incidence * regional_multiplier),
                    "prevalence": int(prevalence * regional_multiplier),
                    "deaths": int(base_data.get("deaths_2024", 0) * regional_multiplier)
                },
                "patient_funnel": funnel,
                "regional_distribution": self._get_regional_breakdown(incidence, country)
            }

            self.results["analysis_type"] = "epidemiology"
            self.results["data"] = result

            print(f"✓ Epidemiology analysis complete")
            return result

        except Exception as e:
            print(f"✗ Epidemiology analysis error: {e}")
            return {}

    def calculate_market_size(self, condition: str, target: Optional[str] = None,
                             annual_price: float = 50000) -> Dict[str, Any]:
        """Calculate current and forecast market size."""
        try:
            print(f"Calculating market size for: {condition}" + (f" (target: {target})" if target else ""))

            # Get epidemiology
            epi_data = self.analyze_epidemiology(condition)
            addressable = epi_data["patient_funnel"]["treatable"]

            # Current market
            current_market = addressable * annual_price

            # Forecast (5 years)
            forecast = self._generate_forecast(current_market, growth_rate=0.08)

            result = {
                "condition": condition,
                "target": target or "All therapies",
                "year": 2024,
                "addressable_population": addressable,
                "assumed_annual_price": annual_price,
                "current_market": current_market,
                "forecast": forecast,
                "regional_markets": self._regional_market_breakdown(addressable, annual_price)
            }

            self.results["analysis_type"] = "market_size"
            self.results["data"] = result

            print(f"✓ Market analysis complete")
            return result

        except Exception as e:
            print(f"✗ Market size calculation error: {e}")
            return {}

    def _normalize_condition(self, condition: str) -> str:
        """Normalize condition name to match GBD data."""
        mapping = {
            "nsclc": "lung_cancer",
            "non-small cell lung cancer": "lung_cancer",
            "lung cancer": "lung_cancer",
            "crc": "colorectal_cancer",
            "colorectal cancer": "colorectal_cancer",
            "breast cancer": "breast_cancer",
            "prostate cancer": "prostate_cancer"
        }
        return mapping.get(condition.lower(), condition.lower())

    def _get_regional_multiplier(self, country: str) -> float:
        """Get regional population multiplier for a country."""
        country_multipliers = {
            "China": self.REGIONAL_DISTRIBUTION["China"],
            "United States": self.REGIONAL_DISTRIBUTION["United States"],
            "US": self.REGIONAL_DISTRIBUTION["United States"],
            "Europe": sum(self.REGIONAL_DISTRIBUTION.get(k, 0) for k in
                          ["Germany", "France", "UK", "Italy", "Spain"]),
            "Japan": self.REGIONAL_DISTRIBUTION["Japan"],
            "CN": self.REGIONAL_DISTRIBUTION["China"]
        }
        return country_multipliers.get(country, 1.0)

    def _calculate_patient_funnel(self, incidence: int, multiplier: float = 1.0) -> Dict:
        """Calculate patient funnel from diagnosis to treatment."""
        incidence_region = int(incidence * multiplier)

        # Funnel assumptions
        diagnosed_pct = 0.85  # 85% get diagnosed
        tested_pct = 0.70     # 70% get biomarker tested
        positive_pct = 0.17    # 17% have the mutation
        eligible_pct = 0.75    # 75% eligible for treatment
        access_pct = 0.65      # 65% can access treatment

        return {
            "total_incidence": incidence_region,
            "diagnosed": int(incidence_region * diagnosed_pct),
            "tested": int(incidence_region * diagnosed_pct * tested_pct),
            "biomarker_positive": int(incidence_region * diagnosed_pct * tested_pct * positive_pct),
            "treatment_eligible": int(incidence_region * diagnosed_pct * tested_pct * positive_pct * eligible_pct),
            "treatable": int(incidence_region * diagnosed_pct * tested_pct * positive_pct * eligible_pct * access_pct)
        }

    def _get_regional_breakdown(self, incidence: int, country: Optional[str]) -> List[Dict]:
        """Get regional breakdown of cases."""
        if country:
            # Single country breakdown simplified
            return [{"region": country, "cases": int(incidence * self._get_regional_multiplier(country))}]

        breakdown = []
        for region, pct in self.REGIONAL_DISTRIBUTION.items():
            breakdown.append({
                "region": region,
                "percentage": pct,
                "cases": int(incidence * pct)
            })
        return breakdown

    def _generate_forecast(self, current_market: float, years: int = 5,
                          growth_rate: float = 0.08) -> List[Dict]:
        """Generate market forecast."""
        forecast = []
        year = 2024
        market = current_market

        for i in range(years + 1):
            forecast.append({
                "year": year + i,
                "market_size": round(market, 2),
                "growth_rate": growth_rate * 100
            })
            market = market * (1 + growth_rate)

        return forecast

    def _regional_market_breakdown(self, addressable: int, price: float) -> List[Dict]:
        """Break down market by region."""
        markets = []
        total_market = addressable * price

        for region, pct in self.REGIONAL_DISTRIBUTION.items():
            regional_patients = int(addressable * pct)
            # Adjust price by region
            regional_price = price * self._get_price_adjustment(region)

            markets.append({
                "region": region,
                "percentage": pct,
                "patients": regional_patients,
                "price": regional_price,
                "market": regional_patients * regional_price
            })

        return sorted(markets, key=lambda x: x["market"], reverse=True)

    def _get_price_adjustment(self, region: str) -> float:
        """Get regional price adjustment."""
        adjustments = {
            "United States": 1.0,
            "US": 1.0,
            "Europe": 0.71,
            "Japan": 0.58,
            "China": 0.38,
            "CN": 0.38,
            "Other Asia": 0.35,
            "Other": 0.50
        }
        return adjustments.get(region, 0.5)

    def save(self, output: str):
        """Save results to file."""
        with open(output, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"✓ Results saved to {output}")


def main():
    parser = argparse.ArgumentParser(description="Market analysis and epidemiology")
    parser.add_argument("--condition", help="Disease/condition name")
    parser.add_argument("--target", help="Target/drug for market sizing")
    parser.add_argument("--country", help="Country for regional analysis")
    parser.add_argument("--epi", action="store_true", help="Epidemiology analysis")
    parser.add_argument("--forecast", action="store_true", help="Generate market forecast")
    parser.add_argument("--price", type=float, default=50000, help="Annual drug price")
    parser.add_argument("--years", type=int, default=10, help="Forecast years")
    parser.add_argument("-o", "--output", help="Output file path")
    parser.add_argument("--format", choices=["json", "summary"], default="json", help="Output format")

    args = parser.parse_args()

    analyzer = MarketAnalyzer()

    if args.epi and args.condition:
        # Epidemiology analysis
        result = analyzer.analyze_epidemiology(args.condition, args.country)

        if args.format == "summary":
            print_epi_summary(result)
        else:
            output = args.output or "epidemiology.json"
            analyzer.save(output)

    elif args.condition and args.target:
        # Market sizing with target
        result = analyzer.calculate_market_size(args.condition, args.target, args.price)

        if args.format == "summary":
            print_market_summary(result)
        else:
            output = args.output or "market_analysis.json"
            analyzer.save(output)

    elif args.forecast:
        # Forecast generation
        result = analyzer.calculate_market_size(args.condition or "cancer", args.price)
        # Extend forecast
        result["forecast"] = analyzer._generate_forecast(result["current_market"], args.years)

        if args.format == "summary":
            print_forecast_summary(result)
        else:
            output = args.output or "market_forecast.json"
            analyzer.save(output)
    else:
        parser.print_help()


def print_epi_summary(data: Dict):
    """Print epidemiology summary."""
    print("\n" + "="*60)
    print(f"EPIDEMIOLOGY: {data['condition']} ({data['country']})")
    print("="*60 + "\n")

    epi = data["epidemiology"]
    print(f"**Incidence:** {epi['incidence']:,}")
    print(f"**Prevalence:** {epi['prevalence']:,}")
    print(f"**Deaths:** {epi['deaths']:,}")

    print(f"\n**Patient Funnel:**")
    for key, value in data["patient_funnel"].items():
        print(f"  {key.replace('_', ' ').title()}: {value:,}")

    print(f"\n**Regional Distribution:**")
    for region in data["regional_distribution"][:5]:
        print(f"  {region['region']}: {region['cases']:,} ({region['percentage']*100:.1f}%)")

    print("\n" + "="*60 + "\n")


def print_market_summary(data: Dict):
    """Print market summary."""
    print("\n" + "="*60)
    print(f"MARKET ANALYSIS: {data['condition']} - {data['target']}")
    print("="*60 + "\n")

    print(f"**Addressable Population:** {data['addressable_population']:,}")
    print(f"**Assumed Annual Price:** ${data['assumed_annual_price']:,.0f}")
    print(f"**Current Market:** ${data['current_market']:,.0f}")

    print(f"\n**Forecast:**")
    for year in data["forecast"][:6]:
        print(f"  {year['year']}: ${year['market_size']:,.0f} ({year['growth_rate']:.1f}% growth)")

    print(f"\n**Regional Markets:**")
    for region in data["regional_markets"][:5]:
        print(f"  {region['region']}: ${region['market']:,.0f} ({region['percentage']*100:.1f%)")

    print("\n" + "="*60 + "\n")


def print_forecast_summary(data: Dict):
    """Print forecast summary."""
    print("\n" + "="*60)
    print("MARKET FORECAST")
    print("="*60 + "\n")

    print(f"**Base Market (2024):** ${data['current_market']:,.0f}")

    for year in data["forecast"]:
        print(f"  {year['year']}: ${year['market_size']:,.0f} (+{year['growth_rate']:.1f%)")

    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
