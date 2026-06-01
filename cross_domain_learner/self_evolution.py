"""
Self-evolution module.

Orchestrates daily frontier scans, cross-domain synthesis, and crossover
innovation to continuously expand the system's knowledge and capabilities.
"""

from __future__ import annotations

import datetime
import json
import logging
import random
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

from .core import (
    CertifiedFrontier,
    CrossDomainLearner,
    CrossDomainLink,
    CrossoverHypothesis,
    _utcnow,
)

logger = logging.getLogger(__name__)


@dataclass
class EvolutionCycle:
    """Record of a single evolution cycle (scan, synthesize, innovate)."""

    cycle_number: int
    timestamp: str = field(default_factory=lambda: _utcnow().isoformat())
    frontiers_certified: int = 0
    cross_domain_links: int = 0
    hypotheses_generated: int = 0
    new_insights: List[str] = field(default_factory=list)
    limitations_detected: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "cycle_number": self.cycle_number,
            "timestamp": self.timestamp,
            "frontiers_certified": self.frontiers_certified,
            "cross_domain_links": self.cross_domain_links,
            "hypotheses_generated": self.hypotheses_generated,
            "new_insights": self.new_insights,
            "limitations_detected": self.limitations_detected,
            "recommendations": self.recommendations,
        }


class SelfEvolution:
    """Self-evolution module.

    Runs periodic evolution cycles that:
    1. Scan all domains for new frontier signals
    2. Synthesize cross-domain connections
    3. Generate crossover innovation hypotheses
    4. Perform self-diagnosis and generate improvement recommendations
    """

    def __init__(self, learner: CrossDomainLearner):
        self.learner = learner
        self._cycle_count: int = 0
        self._history: List[EvolutionCycle] = []
        self._discovery_cache: Dict[str, List[str]] = {}

    # ------------------------------------------------------------------
    # Main Evolution Cycle
    # ------------------------------------------------------------------

    def run_cycle(self) -> EvolutionCycle:
        """Execute one full evolution cycle."""
        self._cycle_count += 1
        cycle = EvolutionCycle(cycle_number=self._cycle_count)

        logger.info(f"=== Evolution Cycle #{self._cycle_count} ===")

        # 1. Daily frontier scan
        frontiers = self._scan_frontiers()
        cycle.frontiers_certified = len(frontiers)

        # 2. Cross-domain synthesis
        links = self._synthesize_cross_domain()
        cycle.cross_domain_links = len(links)

        # 3. Crossover innovation
        hypotheses = self._innovate_crossover()
        cycle.hypotheses_generated = len(hypotheses)

        # 4. Self-diagnosis
        diagnosis = self.learner.diagnose()
        cycle.limitations_detected = diagnosis.get("identified_blind_spots", [])
        cycle.recommendations = diagnosis.get("improvement_recommendations", [])

        # 5. Extract key insights
        cycle.new_insights = self._extract_insights(frontiers, links, hypotheses)

        self._history.append(cycle)
        logger.info(
            f"Cycle complete: {cycle.frontiers_certified} frontiers, "
            f"{cycle.cross_domain_links} links, {cycle.hypotheses_generated} hypotheses"
        )
        return cycle

    def run_daily(self, days: int = 1) -> List[EvolutionCycle]:
        """Run evolution cycles simulating daily runs over a period."""
        cycles = []
        for _ in range(days):
            cycle = self.run_cycle()
            cycles.append(cycle)
        return cycles

    # ------------------------------------------------------------------
    # Internal Methods
    # ------------------------------------------------------------------

    def _scan_frontiers(self) -> List[Dict[str, Any]]:
        """Scan all domains for frontier signals."""
        logger.info("Phase 1: Scanning frontiers across all domains...")
        results = self.learner.scan_all_frontiers()
        frontiers_list = []
        for domain, data in results.items():
            if isinstance(data, dict) and data.get("signals"):
                frontiers_list.append(data)
                logger.info(f"  Certified frontier in '{domain}' (confidence={data.get('overall_confidence', 'N/A')})")
        return frontiers_list

    def _synthesize_cross_domain(self) -> List[CrossDomainLink]:
        """Synthesize connections between random domain pairs."""
        logger.info("Phase 2: Synthesizing cross-domain connections...")
        domains = self.learner.domain_registry.domain_keys()
        if len(domains) < 2:
            return []

        # Select interesting pairs - prioritize pairs with low previous overlap
        n_pairs = min(10, len(domains) * (len(domains) - 1) // 2)
        pairs = self._select_pairs(domains, n_pairs)

        links = []
        for d1, d2 in pairs:
            try:
                link = self.learner.cross_domain_synthesis.synthesize(d1, d2)
                links.append(link)
                logger.info(
                    f"  Synthesized {link.domain_a} <-> {link.domain_b}: "
                    f"score={link.similarity_score}, potential={link.innovation_potential}"
                )
            except ValueError as e:
                logger.debug(f"  Skipping pair ({d1}, {d2}): {e}")

        return links

    def _select_pairs(self, domains: List[str], n: int) -> List[Tuple[str, str]]:
        """Select diverse domain pairs for synthesis, avoiding redundancy."""
        import random

        pairs = []
        seen: Set[Tuple[str, str]] = set()
        attempts = 0
        max_attempts = n * 5

        while len(pairs) < n and attempts < max_attempts:
            d1, d2 = random.sample(domains, 2)
            key = (d1, d2) if d1 < d2 else (d2, d1)
            if key not in seen:
                seen.add(key)
                pairs.append(key)
            attempts += 1

        return pairs

    def _innovate_crossover(self) -> List[CrossoverHypothesis]:
        """Generate crossover innovation hypotheses."""
        logger.info("Phase 3: Generating crossover innovations...")
        domains = self.learner.domain_registry.domain_keys()
        if len(domains) < 2:
            return []

        import random
        n_hypotheses = min(5, len(domains))
        selected_pairs = random.sample(
            [(d1, d2) for d1 in domains for d2 in domains if d1 != d2],
            min(n_hypotheses, len(domains) * (len(domains) - 1)),
        )

        hypotheses = []
        for src, tgt in selected_pairs:
            info_src = self.learner.domain_registry.get(src)
            if info_src and info_src["keywords"]:
                concept = random.choice(info_src["keywords"])
                hypo = self.learner.crossover_innovation.analogical_map(src, tgt, concept)
                if hypo:
                    hypotheses.append(hypo)
                    logger.info(
                        f"  Hypothesis: {concept} from {src} -> {tgt}: "
                        f"plausibility={hypo.plausibility}, novelty={hypo.novelty}"
                    )

        return hypotheses

    def _extract_insights(
        self,
        frontiers: List[Dict[str, Any]],
        links: List[CrossDomainLink],
        hypotheses: List[CrossoverHypothesis],
    ) -> List[str]:
        """Extract human-readable key insights from the cycle's outputs."""
        insights = []

        for f in frontiers[:3]:
            domain = f.get("domain", "unknown")
            conf = f.get("overall_confidence", 0)
            insights.append(
                f"Frontier detected in {domain} (confidence: {conf})"
            )

        for link in links[:3]:
            insights.append(
                f"Cross-domain bridge: {link.domain_a} <-> {link.domain_b} "
                f"(potential: {link.innovation_potential})"
            )

        for hypo in hypotheses[:3]:
            insights.append(
                f"Crossover hypothesis: {hypo.source_concept} from {hypo.source_domain} "
                f"applied to {hypo.target_domain}"
            )

        return insights

    # ------------------------------------------------------------------
    # History & Reporting
    # ------------------------------------------------------------------

    def history(self) -> List[EvolutionCycle]:
        """Return all past evolution cycles."""
        return list(self._history)

    def latest_cycle(self) -> Optional[EvolutionCycle]:
        """Return the most recent evolution cycle."""
        return self._history[-1] if self._history else None

    def evolution_summary(self) -> Dict[str, Any]:
        """Return a summary of all evolution activity."""
        total_frontiers = sum(c.frontiers_certified for c in self._history)
        total_links = sum(c.cross_domain_links for c in self._history)
        total_hypotheses = sum(c.hypotheses_generated for c in self._history)

        return {
            "total_cycles": len(self._history),
            "total_frontiers_certified": total_frontiers,
            "total_cross_domain_links": total_links,
            "total_hypotheses_generated": total_hypotheses,
            "average_frontiers_per_cycle": round(total_frontiers / max(len(self._history), 1), 2),
            "average_links_per_cycle": round(total_links / max(len(self._history), 1), 2),
            "recent_insights": self._history[-1].new_insights if self._history else [],
        }
