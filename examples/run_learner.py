#!/usr/bin/env python3
"""
Example: Run the Cross-Domain Learner.

Demonstrates all major capabilities:
  - Domain registration and listing
  - Frontier discovery with certification
  - Cross-domain synthesis
  - Crossover innovation discovery
  - Limitation self-diagnosis
  - Self-evolution cycle
  - GitHub tool discovery
"""

import sys
import os

# Add the parent directory to path so we can import cross_domain_learner
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cross_domain_learner import CrossDomainLearner
from cross_domain_learner.github_discovery import GitHubToolDiscovery
from cross_domain_learner.self_evolution import SelfEvolution


def print_separator(title: str) -> None:
    """Print a section separator with title."""
    width = 72
    print()
    print("=" * width)
    print(f"  {title}")
    print("=" * width)


def main():
    # ------------------------------------------------------------------ #
    # 1. Initialize the Learner
    # ------------------------------------------------------------------ #
    print_separator("1. Initializing Cross-Domain Learner")
    learner = CrossDomainLearner()
    print(f"Domains registered: {learner.domain_registry.count()}")

    domains = learner.domain_registry.domain_names()
    print(f"All domains ({len(domains)}):")
    for i, name in enumerate(domains, 1):
        print(f"  {i:2d}. {name}")

    # ------------------------------------------------------------------ #
    # 2. Frontier Discovery
    # ------------------------------------------------------------------ #
    print_separator("2. Frontier Discovery")

    # Scan a few specific domains
    for domain_key in ["ai_ml", "quantum", "biotech", "climate"]:
        signals = learner.frontier_discovery.scan_domain(domain_key)
        certified = learner.frontier_discovery.certify_frontier(domain_key, signals)
        if certified:
            print(f"\n  [{domain_key}] Certified Frontier:")
            print(f"    Title: {certified.title}")
            print(f"    Confidence: {certified.overall_confidence}")
            print(f"    Steps passed: {sum(certified.certification_steps.values())}/5")
            print(f"    Cross-domain potential: {', '.join(certified.cross_domain_potential[:3])}")

    # ------------------------------------------------------------------ #
    # 3. Cross-Domain Synthesis
    # ------------------------------------------------------------------ #
    print_separator("3. Cross-Domain Synthesis")

    interesting_pairs = [
        ("ai_ml", "neuroscience"),
        ("quantum", "materials"),
        ("biotech", "health"),
        ("climate", "energy"),
        ("cybersecurity", "finance"),
        ("robotics", "sports"),
    ]

    for d1, d2 in interesting_pairs:
        try:
            link = learner.cross_domain_synthesis.synthesize(d1, d2)
            print(f"\n  {link.domain_a} <-> {link.domain_b}:")
            print(f"    Similarity:       {link.similarity_score}")
            print(f"    Innovation pot.:  {link.innovation_potential}")
            print(f"    Shared concepts:  {', '.join(link.shared_concepts[:5]) if link.shared_concepts else '(none)'}")
            print(f"    Insight:          {link.actionable_insight[:100]}...")
        except ValueError as e:
            print(f"  {d1} <-> {d2}: Error - {e}")

    # ------------------------------------------------------------------ #
    # 4. Crossover Innovation
    # ------------------------------------------------------------------ #
    print_separator("4. Crossover Innovation Discovery")

    crossover_pairs = [
        ("ai_ml", "biotech", "transformer architecture"),
        ("quantum", "cybersecurity", "quantum error correction"),
        ("neuroscience", "ai_ml", "synaptic plasticity"),
        ("materials", "energy", "metamaterial design"),
    ]

    for src, tgt, concept in crossover_pairs:
        hypo = learner.crossover_innovation.analogical_map(src, tgt, concept)
        if hypo:
            print(f"\n  {hypo.source_concept}")
            print(f"    {hypo.source_domain} -> {hypo.target_domain}")
            print(f"    Plausibility: {hypo.plausibility}  |  Novelty: {hypo.novelty}")
            print(f"    Hypothesis:  {hypo.hypothesis[:120]}...")

    # Also generate a hybrid hypothesis
    hybrid = learner.crossover_innovation.generate_hybrid_hypothesis(
        "neuroscience", "ai_ml", "neuromorphic cognitive architecture"
    )
    print(f"\n  Hybrid hypothesis:")
    print(f"    {hybrid.hypothesis[:150]}...")
    print(f"    Plausibility: {hybrid.plausibility}  |  Novelty: {hybrid.novelty}")

    # ------------------------------------------------------------------ #
    # 5. Limitation Self-Diagnosis
    # ------------------------------------------------------------------ #
    print_separator("5. Limitation Self-Diagnosis")

    diagnosis = learner.diagnose()
    print(f"  Overall health: {diagnosis['overall_health']}")
    if diagnosis["identified_blind_spots"]:
        print(f"  Blind spots ({len(diagnosis['identified_blind_spots'])}):")
        for spot in diagnosis["identified_blind_spots"]:
            print(f"    - {spot}")
    else:
        print("  No blind spots detected.")
    print(f"  Recommendations:")
    for rec in diagnosis["improvement_recommendations"][:3]:
        print(f"    - {rec}")

    # ------------------------------------------------------------------ #
    # 6. Self-Evolution Cycle
    # ------------------------------------------------------------------ #
    print_separator("6. Self-Evolution Cycle")

    evolution = SelfEvolution(learner)
    cycle = evolution.run_cycle()

    print(f"  Cycle #{cycle.cycle_number}")
    print(f"  Frontiers certified:  {cycle.frontiers_certified}")
    print(f"  Cross-domain links:   {cycle.cross_domain_links}")
    print(f"  Hypotheses generated: {cycle.hypotheses_generated}")
    print(f"  Key insights:")
    for insight in cycle.new_insights[:5]:
        print(f"    - {insight}")

    summary = evolution.evolution_summary()
    print(f"\n  Evolution summary: {summary['total_cycles']} cycle(s)")

    # ------------------------------------------------------------------ #
    # 7. GitHub Tool Discovery
    # ------------------------------------------------------------------ #
    print_separator("7. GitHub Tool Discovery")

    ghtd = GitHubToolDiscovery()

    domain_keywords = {
        "ai_ml": ["machine learning", "deep learning", "transformer"],
        "quantum": ["quantum computing", "quantum algorithm"],
        "biotech": ["bioinformatics", "genomics", "CRISPR"],
    }

    results = ghtd.discover_all_domains(domain_keywords, max_per_domain=3)

    for domain, evals in results.items():
        print(f"\n  [{domain}] Top repos:")
        for i, repo in enumerate(evals[:3], 1):
            print(f"    {i}. {repo.repo_name}")
            print(f"       Score: {repo.overall_score}  |  Stars: {repo.stars}")
            print(f"       Quality: {repo.code_quality}  Maintenance: {repo.maintenance}")
            print(f"       Relevance: {repo.relevance}  Community: {repo.community}")

    # ------------------------------------------------------------------ #
    # 8. System Summary
    # ------------------------------------------------------------------ #
    print_separator("8. System Summary")

    summary = learner.summary()
    print(f"  Registered domains:      {summary['domains_registered']}")
    print(f"  Certified frontiers:     {summary['frontier_summary']['total_frontiers_certified']}")
    print(f"  Cross-domain links:      {summary['cross_domain_links']}")
    print(f"  Crossover hypotheses:    {summary['hypotheses_generated']}")

    print()
    print("Done. Cross-Domain Learner is fully operational.")


if __name__ == "__main__":
    main()
