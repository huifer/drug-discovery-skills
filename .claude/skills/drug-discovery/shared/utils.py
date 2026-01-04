#!/usr/bin/env python3
"""
Shared utility functions for drug discovery skills.

Common utilities for API requests, data processing, and formatting.
"""

import json
import time
from typing import Dict, Any, List, Optional
from datetime import datetime
import requests


class RateLimiter:
    """Simple rate limiter for API requests."""

    def __init__(self, requests_per_second: float = 3.0):
        self.min_interval = 1.0 / requests_per_second
        self.last_request = 0

    def wait(self):
        """Wait if necessary to maintain rate limit."""
        elapsed = time.time() - self.last_request
        if elapsed < self.min_interval:
            time.sleep(self.min_interval - elapsed)
        self.last_request = time.time()


class APIClient:
    """Base API client with common functionality."""

    def __init__(self, base_url: str, rate_limit: float = 3.0, timeout: int = 30):
        self.base_url = base_url
        self.rate_limiter = RateLimiter(rate_limit)
        self.timeout = timeout
        self.session = requests.Session()

    def get(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> Dict[str, Any]:
        """Make a GET request with rate limiting."""
        self.rate_limiter.wait()

        url = f"{self.base_url}/{endpoint}" if not endpoint.startswith("http") else endpoint
        response = self.session.get(url, params=params, timeout=self.timeout or kwargs.get('timeout'), **kwargs)
        response.raise_for_status()
        return response.json()

    def get_text(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> str:
        """Make a GET request returning text."""
        self.rate_limiter.wait()

        url = f"{self.base_url}/{endpoint}" if not endpoint.startswith("http") else endpoint
        response = self.session.get(url, params=params, timeout=self.timeout or kwargs.get('timeout'), **kwargs)
        response.raise_for_status()
        return response.text


def safe_get(data: Dict[str, Any], *keys, default=None):
    """Safely get nested dictionary values."""
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key)
            if data is None:
                return default
        else:
            return default
    return data


def format_date(date_str: str, input_format: str = "%Y-%m-%d", output_format: str = "%Y-%m-%d") -> str:
    """Format date string."""
    try:
        dt = datetime.strptime(date_str, input_format)
        return dt.strftime(output_format)
    except:
        return date_str


def parse_ensembl_id(ensg_id: str) -> str:
    """Extract and validate Ensembl gene ID."""
    ensg_id = ensg_id.strip()
    if not ensg_id.startswith("ENSG"):
        raise ValueError(f"Invalid Ensembl ID: {ensg_id}")
    return ensg_id


def parse_uniprot_id(uniprot_id: str) -> str:
    """Extract and validate UniProt ID."""
    uniprot_id = uniprot_id.strip()
    if len(uniprot_id) not in [6, 10] or not uniprot_id.isalnum():
        raise ValueError(f"Invalid UniProt ID: {uniprot_id}")
    return uniprot_id.upper()


def normalize_gene_symbol(symbol: str) -> str:
    """Normalize gene symbol to HGNC format."""
    return symbol.strip().upper()


def chunk_list(items: List, chunk_size: int) -> List[List]:
    """Split a list into chunks."""
    return [items[i:i + chunk_size] for i in range(0, len(items), chunk_size)]


def deduplicate_preserve_order(items: List) -> List:
    """Remove duplicates while preserving order."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def merge_dicts(*dicts: Dict[str, Any]) -> Dict[str, Any]:
    """Merge multiple dictionaries deeply."""
    result = {}
    for d in dicts:
        for key, value in d.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = merge_dicts(result[key], value)
            else:
                result[key] = value
    return result


def calculate_cagr(start_value: float, end_value: float, periods: int) -> float:
    """Calculate compound annual growth rate."""
    if start_value <= 0 or periods <= 0:
        return 0.0
    return ((end_value / start_value) ** (1 / periods) - 1) * 100


def format_number(value: float, decimals: int = 1) -> str:
    """Format number with appropriate precision."""
    if value >= 1000000:
        return f"{value / 1000000:.{decimals}f}M"
    elif value >= 1000:
        return f"{value / 1000:.{decimals}f}K"
    else:
        return f"{value:.{decimals}f}"


def format_percent(value: float, decimals: int = 1) -> str:
    """Format as percentage."""
    return f"{value:.{decimals}f}%"


def get_timestamp() -> str:
    """Get current timestamp in ISO format."""
    return datetime.now().isoformat()


def load_json_file(filepath: str) -> Dict[str, Any]:
    """Load JSON from file."""
    with open(filepath, 'r') as f:
        return json.load(f)


def save_json_file(data: Dict[str, Any], filepath: str, indent: int = 2):
    """Save data to JSON file."""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=indent)


def print_progress(current: int, total: int, prefix: str = ""):
    """Print progress bar."""
    percent = (current / total) * 100
    bar_length = 50
    filled = int(bar_length * current / total)
    bar = '█' * filled + '░' * (bar_length - filled)
    print(f'\r{prefix}[{bar}] {percent:.1f}%', end='', flush=True)
    if current == total:
        print()


class DataAggregator:
    """Aggregate data from multiple sources."""

    def __init__(self):
        self.sources = {}
        self.errors = []

    def add_source(self, name: str, data: Dict[str, Any]):
        """Add data from a source."""
        self.sources[name] = {
            "data": data,
            "timestamp": get_timestamp(),
            "success": True
        }

    def add_error(self, source: str, error: str):
        """Record an error from a source."""
        self.errors.append({
            "source": source,
            "error": error,
            "timestamp": get_timestamp()
        })

    def get_combined(self) -> Dict[str, Any]:
        """Get combined data from all sources."""
        return {
            "sources": list(self.sources.keys()),
            "data": {name: info["data"] for name, info in self.sources.items()},
            "errors": self.errors,
            "timestamp": get_timestamp()
        }

    def is_complete(self) -> bool:
        """Check if all sources succeeded."""
        return len(self.errors) == 0 and len(self.sources) > 0


# Gene name mapping for common aliases
GENE_ALIASES = {
    "HER1": "EGFR",
    "HER2": "ERBB2",
    "HER3": "ERBB3",
    "HER4": "ERBB4",
    "CDK4/6": ["CDK4", "CDK6"],
    # Add more as needed
}


def resolve_gene_alias(name: str) -> str:
    """Resolve gene name alias to standard symbol."""
    normalized = normalize_gene_symbol(name)
    return GENE_ALIASES.get(normalized, normalized)


# MeSH term helpers
def get_mesh_url(mesh_id: str) -> str:
    """Get MeSH browser URL."""
    return f"https://meshb.nlm.nih.gov/record/ui?ui={mesh_id}"


def get_pubmed_url(pmid: str) -> str:
    """Get PubMed URL."""
    return f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"


def get_clinical_trials_url(nct_id: str) -> str:
    """Get ClinicalTrials.gov URL."""
    return f"https://clinicaltrials.gov/ct2/show/{nct_id}"


# Export key utilities
__all__ = [
    "RateLimiter",
    "APIClient",
    "safe_get",
    "format_date",
    "parse_ensembl_id",
    "parse_uniprot_id",
    "normalize_gene_symbol",
    "chunk_list",
    "deduplicate_preserve_order",
    "merge_dicts",
    "calculate_cagr",
    "format_number",
    "format_percent",
    "get_timestamp",
    "load_json_file",
    "save_json_file",
    "print_progress",
    "DataAggregator",
    "resolve_gene_alias",
    "get_mesh_url",
    "get_pubmed_url",
    "get_clinical_trials_url",
]
