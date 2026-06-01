"""
Cross-Domain Learner - An AI-driven engine for frontier discovery and
cross-domain innovation synthesis across 24+ scientific and technical domains.

Copyright (c) 2026 Cross-Domain Learner Contributors
Licensed under the MIT License.
"""

from .core import (
    DomainRegistry,
    FrontierDiscovery,
    CrossDomainSynthesis,
    CrossoverInnovation,
    LimitationSelfDiagnosis,
    CrossDomainLearner,
)
from .github_discovery import GitHubToolDiscovery
from .self_evolution import SelfEvolution

__all__ = [
    "DomainRegistry",
    "FrontierDiscovery",
    "CrossDomainSynthesis",
    "CrossoverInnovation",
    "LimitationSelfDiagnosis",
    "CrossDomainLearner",
    "GitHubToolDiscovery",
    "SelfEvolution",
]

__version__ = "0.1.0"


def main():
    """CLI entry point for cross-domain-learner."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Cross-Domain Learner - AI-driven frontier discovery and innovation synthesis"
    )
    parser.add_argument(
        "--scan",
        action="store_true",
        help="Run a frontier scan across all domains",
    )
    parser.add_argument(
        "--synthesize",
        type=str,
        nargs="+",
        metavar="DOMAIN",
        help="Synthesize insights between specified domains",
    )
    parser.add_argument(
        "--list-domains",
        action="store_true",
        help="List all registered domains",
    )
    parser.add_argument(
        "--version",
        action="store_true",
        help="Show version and exit",
    )

    args = parser.parse_args()

    if args.version:
        print(f"cross-domain-learner v{__version__}")
        return

    learner = CrossDomainLearner()

    if args.list_domains:
        print("Registered domains:")
        for name, info in learner.domain_registry.domains.items():
            print(f"  - {name}: {info['description']}")
        return

    if args.scan:
        print("Running frontier scan across all domains...")
        results = learner.scan_all_frontiers()
        for domain, discoveries in results.items():
            print(f"\n  [{domain}] {len(discoveries)} frontier signals detected")
            for d in discoveries[:3]:
                print(f"    - {d.get('signal', 'N/A')}")
        return

    if args.synthesize:
        if len(args.synthesize) < 2:
            print("Error: --synthesize requires at least two domain names.")
            return
        d1, d2 = args.synthesize[:2]
        print(f"Synthesizing insights between '{d1}' and '{d2}'...")
        result = learner.synthesize(d1, d2)
        print(f"  Synthesis score: {result.get('score', 'N/A')}")
        print(f"  Key insight: {result.get('insight', 'N/A')}")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
