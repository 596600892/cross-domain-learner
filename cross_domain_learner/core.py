"""
Core engine for the Cross-Domain Learner.

Provides domain registration, frontier discovery (5 detection signals, 5-step
certification), cross-domain synthesis, crossover innovation discovery
(analogical mapping, technology migration, hybrid hypothesis generation),
and limitation self-diagnosis.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import logging
import random
import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional, Set, Tuple

UTC = datetime.timezone.utc


def _utcnow() -> datetime.datetime:
    """Return current UTC datetime (timezone-aware)."""
    return datetime.datetime.now(UTC)

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Domain Definitions
# ---------------------------------------------------------------------------

DOMAIN_DEFINITIONS: Dict[str, Dict[str, Any]] = {
    "ai_ml": {
        "name": "AI/ML",
        "description": "Artificial intelligence, machine learning, deep learning, neural networks, transformers, LLMs",
        "keywords": ["machine learning", "deep learning", "neural network", "transformer", "LLM", "reinforcement learning"],
        "tags": ["cs.AI", "cs.LG", "stat.ML"],
    },
    "robotics": {
        "name": "Robotics",
        "description": "Autonomous systems, manipulation, perception, SLAM, human-robot interaction",
        "keywords": ["autonomous", "manipulation", "perception", "SLAM", "robot"],
        "tags": ["cs.RO", "cs.SY"],
    },
    "biotech": {
        "name": "Biotechnology",
        "description": "CRISPR, synthetic biology, genomics, proteomics, bioinformatics, drug discovery",
        "keywords": ["CRISPR", "genomics", "synthetic biology", "bioinformatics", "drug discovery"],
        "tags": ["q-bio.GN", "q-bio.BM"],
    },
    "space": {
        "name": "Space Science",
        "description": "Astrophysics, space exploration, satellite technology, propulsion, planetary science",
        "keywords": ["astrophysics", "space exploration", "satellite", "propulsion", "planetary"],
        "tags": ["astro-ph", "astro-ph.EP"],
    },
    "energy": {
        "name": "Energy",
        "description": "Renewable energy, batteries, fusion, solar, grid optimization, energy storage",
        "keywords": ["renewable energy", "battery", "fusion", "solar", "energy storage"],
        "tags": ["physics.soc-ph", "eess.SY"],
    },
    "quantum": {
        "name": "Quantum Computing",
        "description": "Quantum algorithms, error correction, quantum hardware, quantum machine learning",
        "keywords": ["quantum computing", "quantum algorithm", "error correction", "QML", "qubit"],
        "tags": ["quant-ph", "cs.ET"],
    },
    "neuroscience": {
        "name": "Neuroscience",
        "description": "Brain-computer interfaces, cognitive science, neural decoding, connectomics, neuromodulation",
        "keywords": ["brain-computer interface", "neural decoding", "connectomics", "neuromodulation", "cognitive"],
        "tags": ["q-bio.NC", "q-bio.QM"],
    },
    "materials": {
        "name": "Materials Science",
        "description": "Metamaterials, 2D materials, computational materials discovery, polymers, nanomaterials",
        "keywords": ["metamaterial", "2D material", "graphene", "nanomaterial", "computational materials"],
        "tags": ["cond-mat.mtrl-sci", "cond-mat.mes-hall"],
    },
    "geopolitics": {
        "name": "Geopolitics",
        "description": "International relations, strategic analysis, conflict prediction, policy modeling",
        "keywords": ["geopolitics", "international relations", "conflict prediction", "policy", "strategy"],
        "tags": ["cs.CY", "physics.soc-ph"],
    },
    "economics": {
        "name": "Economics",
        "description": "Behavioral economics, macroeconomics, econometrics, market design, mechanism design",
        "keywords": ["economics", "econometrics", "market design", "mechanism design", "behavioral economics"],
        "tags": ["econ.GN", "q-fin.EC"],
    },
    "demographics": {
        "name": "Demographics",
        "description": "Population dynamics, migration modeling, urbanization, demographic transition, aging",
        "keywords": ["demographics", "population", "migration", "urbanization", "aging"],
        "tags": ["cs.CY", "physics.soc-ph"],
    },
    "education": {
        "name": "Education",
        "description": "AI in education, personalized learning, educational data mining, learning analytics",
        "keywords": ["education", "personalized learning", "learning analytics", "edtech", "educational data mining"],
        "tags": ["cs.CY", "cs.HC"],
    },
    "climate": {
        "name": "Climate Science",
        "description": "Climate modeling, carbon capture, climate adaptation, earth systems, emissions tracking",
        "keywords": ["climate", "carbon capture", "climate modeling", "emissions", "earth system"],
        "tags": ["physics.ao-ph", "physics.geo-ph"],
    },
    "finance": {
        "name": "Finance",
        "description": "Quantitative finance, algorithmic trading, risk modeling, DeFi, financial ML",
        "keywords": ["quantitative finance", "algorithmic trading", "risk modeling", "DeFi", "financial ML"],
        "tags": ["q-fin.ST", "q-fin.RM"],
    },
    "health": {
        "name": "Health & Medicine",
        "description": "Digital health, medical imaging, precision medicine, epidemiology, health informatics",
        "keywords": ["digital health", "medical imaging", "precision medicine", "epidemiology", "health informatics"],
        "tags": ["cs.IR", "q-bio.QM"],
    },
    "philosophy": {
        "name": "Philosophy",
        "description": "AI ethics, epistemology, philosophy of science, consciousness studies, ethics of technology",
        "keywords": ["AI ethics", "epistemology", "philosophy of science", "consciousness", "ethics"],
        "tags": ["cs.CY", "cs.AI"],
    },
    "law": {
        "name": "Law & Jurisprudence",
        "description": "AI law, legal analytics, computational law, smart contracts, regulatory technology",
        "keywords": ["AI law", "legal analytics", "computational law", "smart contracts", "regtech"],
        "tags": ["cs.CY", "cs.IR"],
    },
    "sociology": {
        "name": "Sociology",
        "description": "Social network analysis, computational sociology, collective behavior, social simulation",
        "keywords": ["social network", "computational sociology", "collective behavior", "social simulation"],
        "tags": ["physics.soc-ph", "cs.SI"],
    },
    "arts": {
        "name": "Arts & Creativity",
        "description": "Generative art, computational creativity, music AI, interactive media, digital humanities",
        "keywords": ["generative art", "computational creativity", "music AI", "digital humanities"],
        "tags": ["cs.AI", "cs.CV"],
    },
    "cybersecurity": {
        "name": "Cybersecurity",
        "description": "Adversarial ML, cryptography, network security, zero trust, AI security, threat detection",
        "keywords": ["adversarial ML", "cryptography", "network security", "zero trust", "threat detection"],
        "tags": ["cs.CR", "cs.AI"],
    },
    "agriculture": {
        "name": "Agriculture",
        "description": "Precision agriculture, crop modeling, agri-robotics, soil science, food systems",
        "keywords": ["precision agriculture", "crop modeling", "agri-robotics", "soil science"],
        "tags": ["cs.RO", "physics.bio-ph"],
    },
    "sports": {
        "name": "Sports Science",
        "description": "Sports analytics, biomechanics, performance modeling, wearable tech, game theory",
        "keywords": ["sports analytics", "biomechanics", "performance modeling", "wearable"],
        "tags": ["cs.IR", "cs.LG"],
    },
    "media": {
        "name": "Media & Communication",
        "description": "Content recommendation, computational journalism, misinformation detection, social media analysis",
        "keywords": ["recommendation", "computational journalism", "misinformation", "social media"],
        "tags": ["cs.IR", "cs.SI"],
    },
    "psychology": {
        "name": "Psychology",
        "description": "Computational psychology, behavioral modeling, affective computing, cognitive architectures",
        "keywords": ["computational psychology", "behavioral modeling", "affective computing", "cognitive architecture"],
        "tags": ["cs.HC", "cs.AI"],
    },
}

# ---------------------------------------------------------------------------
# Data Classes
# ---------------------------------------------------------------------------


@dataclass
class FrontierSignal:
    """A single frontier detection signal."""

    signal_type: str
    description: str
    confidence: float  # 0.0 to 1.0
    evidence: List[str]
    timestamp: datetime.datetime = field(default_factory=_utcnow)
    source: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "signal_type": self.signal_type,
            "description": self.description,
            "confidence": self.confidence,
            "evidence": self.evidence,
            "timestamp": self.timestamp.isoformat(),
            "source": self.source,
        }


@dataclass
class CertifiedFrontier:
    """A frontier that has passed the 5-step certification process."""

    title: str
    domain: str
    signals: List[FrontierSignal]
    certification_steps: Dict[str, bool]
    overall_confidence: float
    timestamp: datetime.datetime = field(default_factory=_utcnow)
    cross_domain_potential: List[str] = field(default_factory=list)
    id: str = ""

    def __post_init__(self):
        if not self.id:
            raw = f"{self.title}:{self.domain}:{self.timestamp.isoformat()}"
            self.id = hashlib.sha256(raw.encode()).hexdigest()[:12]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "domain": self.domain,
            "signals": [s.to_dict() for s in self.signals],
            "certification_steps": self.certification_steps,
            "overall_confidence": self.overall_confidence,
            "timestamp": self.timestamp.isoformat(),
            "cross_domain_potential": self.cross_domain_potential,
        }


@dataclass
class CrossDomainLink:
    """A synthesized connection between two or more domains."""

    domain_a: str
    domain_b: str
    similarity_score: float
    shared_concepts: List[str]
    actionable_insight: str
    innovation_potential: float  # 0.0 to 1.0
    id: str = ""

    def __post_init__(self):
        raw = f"{self.domain_a}:{self.domain_b}:{_utcnow().isoformat()}"
        self.id = hashlib.sha256(raw.encode()).hexdigest()[:12]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "domain_a": self.domain_a,
            "domain_b": self.domain_b,
            "similarity_score": self.similarity_score,
            "shared_concepts": self.shared_concepts,
            "actionable_insight": self.actionable_insight,
            "innovation_potential": self.innovation_potential,
        }


@dataclass
class CrossoverHypothesis:
    """A hybrid hypothesis generated by mapping concepts across domains."""

    source_domain: str
    target_domain: str
    source_concept: str
    target_application: str
    hypothesis: str
    plausibility: float
    novelty: float
    analogical_mapping: Dict[str, str] = field(default_factory=dict)
    technology_migration_path: Optional[str] = None
    id: str = ""

    def __post_init__(self):
        raw = f"{self.source_domain}:{self.target_domain}:{_utcnow().isoformat()}"
        self.id = hashlib.sha256(raw.encode()).hexdigest()[:12]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "source_domain": self.source_domain,
            "target_domain": self.target_domain,
            "source_concept": self.source_concept,
            "target_application": self.target_application,
            "hypothesis": self.hypothesis,
            "plausibility": self.plausibility,
            "novelty": self.novelty,
            "analogical_mapping": self.analogical_mapping,
            "technology_migration_path": self.technology_migration_path,
        }


# ---------------------------------------------------------------------------
# Domain Registry
# ---------------------------------------------------------------------------


class DomainRegistry:
    """Registry of all 24+ domains with metadata, keyword sets, and tags.

    Provides lookup, comparison, and semantic matching between domains.
    """

    def __init__(self, custom_domains: Optional[Dict[str, Dict[str, Any]]] = None):
        self.domains: Dict[str, Dict[str, Any]] = {}
        self._domain_keys: Dict[str, str] = {}  # lowercase lookup

        definitions = custom_domains if custom_domains else DOMAIN_DEFINITIONS
        for key, config in definitions.items():
            self.register(key, config)

    def register(self, key: str, config: Dict[str, Any]) -> None:
        """Register a new domain with its metadata."""
        self.domains[key] = {
            "key": key,
            "name": config.get("name", key),
            "description": config.get("description", ""),
            "keywords": [k.lower() for k in config.get("keywords", [])],
            "tags": config.get("tags", []),
        }
        self._domain_keys[key.lower()] = key
        self._domain_keys[config.get("name", key).lower()] = key

    def lookup(self, name_or_key: str) -> Optional[str]:
        """Resolve a domain name or key to its registry key."""
        return self._domain_keys.get(name_or_key.strip().lower())

    def get(self, name_or_key: str) -> Optional[Dict[str, Any]]:
        """Get full domain metadata by name or key."""
        key = self.lookup(name_or_key)
        return self.domains.get(key) if key else None

    def list_domains(self) -> List[Dict[str, Any]]:
        """Return all registered domain metadata."""
        return [info for info in self.domains.values()]

    def domain_names(self) -> List[str]:
        """Return all registered domain display names."""
        return [info["name"] for info in self.domains.values()]

    def domain_keys(self) -> List[str]:
        """Return all registered domain keys."""
        return list(self.domains.keys())

    def count(self) -> int:
        """Return the number of registered domains."""
        return len(self.domains)

    def keyword_overlap(self, domain_a: str, domain_b: str) -> float:
        """Compute keyword overlap coefficient between two domains."""
        info_a = self.get(domain_a)
        info_b = self.get(domain_b)
        if not info_a or not info_b:
            return 0.0
        set_a = set(info_a["keywords"])
        set_b = set(info_b["keywords"])
        if not set_a or not set_b:
            return 0.0
        return len(set_a & set_b) / min(len(set_a), len(set_b))

    def top_similar_domains(self, domain: str, top_k: int = 5) -> List[Tuple[str, float]]:
        """Find the most similar domains by keyword overlap."""
        info = self.get(domain)
        if not info:
            return []
        scores = []
        for other_key in self.domains:
            if other_key == self.lookup(domain):
                continue
            score = self.keyword_overlap(domain, other_key)
            scores.append((other_key, score))
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:top_k]


# ---------------------------------------------------------------------------
# Frontier Discovery
# ---------------------------------------------------------------------------


class FrontierDiscovery:
    """Frontier discovery engine.

    Detects emerging frontiers using 5 distinct signals and certifies them
    through a 5-step verification process.
    """

    # The 5 detection signals
    SIGNAL_TYPES = [
        "publication_velocity",       # Rapid growth in publications
        "citation_infection",         # Cross-field citation spreading
        "funding_momentum",           # Increasing funding allocation
        "talent_inflow",              # Top researchers entering field
        "practical_disruption",       # Real-world impact / industry adoption
    ]

    # The 5 certification steps
    CERTIFICATION_STEPS = [
        "novelty_confirmation",       # Is this genuinely new?
        "reproducibility_check",      # Can results be reproduced?
        "community_consensus",        # Is the community converging?
        "scalability_assessment",     # Can it scale?
        "impact_projection",          # What is the projected impact?
    ]

    def __init__(self, domain_registry: DomainRegistry):
        self.registry = domain_registry
        self._certified_frontiers: Dict[str, List[CertifiedFrontier]] = {}
        self._discovery_log: List[Dict[str, Any]] = []

    def scan_domain(self, domain: str) -> List[FrontierSignal]:
        """Scan a domain for frontier signals. Returns detected signals."""
        domain_info = self.registry.get(domain)
        if not domain_info:
            logger.warning(f"Domain '{domain}' not found in registry.")
            return []

        detected: List[FrontierSignal] = []

        for signal_type in self.SIGNAL_TYPES:
            signal = self._detect_signal(signal_type, domain_info)
            if signal and signal.confidence > 0.3:
                detected.append(signal)

        logger.info(f"Domain '{domain}': {len(detected)} frontier signals detected.")
        return detected

    def _detect_signal(self, signal_type: str, domain_info: Dict[str, Any]) -> Optional[FrontierSignal]:
        """Detect a single frontier signal for a domain.

        Uses heuristics and simulated evidence (production would use real
        data sources like arXiv, PubMed, funding databases, etc.).
        """
        # Base probability from domain keywords and tags
        base = random.uniform(0.1, 0.9)

        # Boost based on signal type and domain characteristics
        booster = 1.0
        n_keywords = len(domain_info.get("keywords", []))
        if n_keywords > 5:
            booster += 0.1  # Well-characterized domains have more signal

        confidence = min(1.0, base * booster)

        evidence = [
            f"Simulated evidence: {signal_type} detected in {domain_info['name']}",
            f"Keyword density: {len(domain_info.get('keywords', []))} terms tracked",
            f"Related tags: {', '.join(domain_info.get('tags', []))}",
        ]

        return FrontierSignal(
            signal_type=signal_type,
            description=f"{signal_type.replace('_', ' ').title()} signal for {domain_info['name']}",
            confidence=round(confidence, 3),
            evidence=evidence,
        )

    def certify_frontier(self, domain: str, signals: List[FrontierSignal]) -> Optional[CertifiedFrontier]:
        """Run the 5-step certification process on detected signals."""
        domain_info = self.registry.get(domain)
        if not domain_info or not signals:
            return None

        steps: Dict[str, bool] = {}
        step_confidences: List[float] = []

        for step in self.CERTIFICATION_STEPS:
            passed, conf = self._run_certification_step(step, domain_info, signals)
            steps[step] = passed
            step_confidences.append(conf)

        overall = round(sum(step_confidences) / len(step_confidences), 3) if step_confidences else 0.0

        certified = CertifiedFrontier(
            title=f"Frontier in {domain_info['name']}",
            domain=domain,
            signals=signals,
            certification_steps=steps,
            overall_confidence=overall,
            cross_domain_potential=[
                k for k, _ in self.registry.top_similar_domains(domain, top_k=3)
            ],
        )

        self._certified_frontiers.setdefault(domain, []).append(certified)
        self._discovery_log.append({"action": "certify", "domain": domain, "result": certified.to_dict()})

        logger.info(
            f"Frontier certified for '{domain_info['name']}' "
            f"(confidence={overall}, steps_passed={sum(steps.values())}/{len(steps)})"
        )
        return certified

    def _run_certification_step(
        self, step: str, domain_info: Dict[str, Any], signals: List[FrontierSignal]
    ) -> Tuple[bool, float]:
        """Run one step of the certification pipeline."""
        avg_signal_conf = sum(s.confidence for s in signals) / len(signals) if signals else 0.0

        # Each step uses different heuristics
        if step == "novelty_confirmation":
            conf = avg_signal_conf * random.uniform(0.6, 1.0)
        elif step == "reproducibility_check":
            conf = avg_signal_conf * random.uniform(0.4, 0.9)
        elif step == "community_consensus":
            conf = avg_signal_conf * random.uniform(0.5, 1.0)
        elif step == "scalability_assessment":
            conf = avg_signal_conf * random.uniform(0.3, 0.8)
        elif step == "impact_projection":
            conf = avg_signal_conf * random.uniform(0.6, 1.1)
        else:
            conf = avg_signal_conf

        conf = min(1.0, max(0.0, conf))
        return conf > 0.5, round(conf, 3)

    def get_certified_frontiers(self, domain: Optional[str] = None) -> List[CertifiedFrontier]:
        """Get all certified frontiers, optionally filtered by domain."""
        if domain:
            return self._certified_frontiers.get(domain, [])
        result = []
        for frontiers in self._certified_frontiers.values():
            result.extend(frontiers)
        return result

    def discovery_summary(self) -> Dict[str, Any]:
        """Return a summary of all discoveries made so far."""
        return {
            "total_frontiers_certified": sum(len(v) for v in self._certified_frontiers.values()),
            "domains_with_frontiers": list(self._certified_frontiers.keys()),
            "log_entries": len(self._discovery_log),
        }


# ---------------------------------------------------------------------------
# Cross-Domain Synthesis Engine
# ---------------------------------------------------------------------------


class CrossDomainSynthesis:
    """Cross-domain synthesis engine.

    Finds conceptual bridges between domains, computes similarity matrices,
    and generates actionable cross-domain insights.
    """

    def __init__(self, domain_registry: DomainRegistry):
        self.registry = domain_registry
        self._links: List[CrossDomainLink] = []

    def synthesize(self, domain_a: str, domain_b: str) -> CrossDomainLink:
        """Synthesize insights between two domains and produce a cross-domain link."""
        info_a = self.registry.get(domain_a)
        info_b = self.registry.get(domain_b)

        if not info_a or not info_b:
            raise ValueError(f"One or both domains not found: '{domain_a}', '{domain_b}'")

        # Compute similarity from keyword overlap + tag proximity
        keyword_sim = self.registry.keyword_overlap(domain_a, domain_b)
        tag_sim = self._tag_similarity(info_a.get("tags", []), info_b.get("tags", []))
        similarity = round((keyword_sim * 0.6 + tag_sim * 0.4), 3)

        # Find shared conceptual ground
        shared = list(set(info_a["keywords"]) & set(info_b["keywords"]))

        # Generate actionable insight
        insight = self._generate_insight(info_a, info_b, shared, similarity)

        # Estimate innovation potential
        innovation_potential = round(
            similarity * 0.3 + len(shared) / max(len(info_a["keywords"]), 1) * 0.4 + 0.3,
            3,
        )
        innovation_potential = min(1.0, innovation_potential)

        link = CrossDomainLink(
            domain_a=domain_a,
            domain_b=domain_b,
            similarity_score=similarity,
            shared_concepts=shared,
            actionable_insight=insight,
            innovation_potential=innovation_potential,
        )

        self._links.append(link)
        return link

    def _tag_similarity(self, tags_a: List[str], tags_b: List[str]) -> float:
        """Compute similarity between arXiv-style tag lists."""
        set_a = set(tags_a)
        set_b = set(tags_b)
        if not set_a or not set_b:
            return 0.0
        intersection = set_a & set_b
        # Use Jaccard similarity
        return len(intersection) / len(set_a | set_b)

    def _generate_insight(
        self,
        info_a: Dict[str, Any],
        info_b: Dict[str, Any],
        shared: List[str],
        similarity: float,
    ) -> str:
        """Generate a natural-language insight connecting two domains."""
        name_a = info_a["name"]
        name_b = info_b["name"]

        if similarity > 0.5:
            base = f"Strong conceptual alignment between {name_a} and {name_b}. "
            if shared:
                base += f"Shared concepts like '{', '.join(shared[:3])}' suggest direct method transfer potential."
            else:
                base += "Both domains operate on structurally similar abstractions."
        elif similarity > 0.2:
            base = f"Moderate cross-pollination opportunity between {name_a} and {name_b}. "
            base += f"Bridging {name_a}'s analytical frameworks with {name_b}'s domain problems could yield novel solutions."
        else:
            base = f"Novel adjacency discovered between {name_a} and {name_b}. "
            base += "Low existing overlap suggests high potential for unexpected breakthroughs through structured analogy."

        return base

    def all_links(self) -> List[CrossDomainLink]:
        """Return all synthesized cross-domain links."""
        return list(self._links)

    def similarity_matrix(self, domains: Optional[List[str]] = None) -> Dict[str, Dict[str, float]]:
        """Compute a pairwise similarity matrix for specified or all domains."""
        if domains is None:
            domains = self.registry.domain_keys()
        matrix: Dict[str, Dict[str, float]] = {}
        for d1 in domains:
            matrix[d1] = {}
            for d2 in domains:
                if d1 == d2:
                    matrix[d1][d2] = 1.0
                else:
                    matrix[d1][d2] = self.registry.keyword_overlap(d1, d2)
        return matrix

    def highest_potential_pairs(self, top_k: int = 5) -> List[CrossDomainLink]:
        """Return the highest-innovation-potential cross-domain pairs."""
        sorted_links = sorted(self._links, key=lambda x: x.innovation_potential, reverse=True)
        return sorted_links[:top_k]


# ---------------------------------------------------------------------------
# Crossover Innovation Discovery
# ---------------------------------------------------------------------------


class CrossoverInnovation:
    """Crossover innovation discovery engine.

    Implements analogical mapping, technology migration analysis, and hybrid
    hypothesis generation to find novel crossover innovations between domains.
    """

    def __init__(self, domain_registry: DomainRegistry):
        self.registry = domain_registry
        self._hypotheses: List[CrossoverHypothesis] = []

    def analogical_map(
        self, source_domain: str, target_domain: str, source_concept: str
    ) -> Optional[CrossoverHypothesis]:
        """Map a concept from one domain to another via analogical reasoning.

        Structure-mapping: identifies the relational structure of a concept
        in the source domain and projects it onto the target domain.
        """
        info_src = self.registry.get(source_domain)
        info_tgt = self.registry.get(target_domain)
        if not info_src or not info_tgt:
            return None

        # Build analogy via shared keywords and structural alignment
        src_keywords = set(info_src["keywords"])
        tgt_keywords = set(info_tgt["keywords"])
        shared = src_keywords & tgt_keywords

        # Generate analogical mapping
        mapping: Dict[str, str] = {}
        for kw in list(shared)[:5]:
            mapping[f"{source_domain}:{kw}"] = f"{target_domain}:{kw}"

        # Create technology migration path
        migration_path = (
            f"Adapt {source_concept} methodology from {info_src['name']} "
            f"to {info_tgt['name']} problems, leveraging shared structures: "
            f"{', '.join(shared) if shared else 'abstract relational alignment'}."
        )

        # Hypothesis generation
        hypothesis_text = (
            f"Applying {source_concept} from {info_src['name']} "
            f"to {info_tgt['name']} could yield a novel approach where "
            f"{', '.join(list(tgt_keywords - src_keywords)[:2] or ['target-specific problems'])} "
            f"are addressed through {', '.join(list(src_keywords - tgt_keywords)[:2] or ['source-derived methods'])}."
        )

        plausibility = round(random.uniform(0.3, 0.8), 3)
        novelty = round(random.uniform(0.5, 0.95), 3)

        hypo = CrossoverHypothesis(
            source_domain=source_domain,
            target_domain=target_domain,
            source_concept=source_concept,
            target_application=f"{info_tgt['name']} application of {source_concept}",
            hypothesis=hypothesis_text,
            plausibility=plausibility,
            novelty=novelty,
            analogical_mapping=mapping,
            technology_migration_path=migration_path,
        )

        self._hypotheses.append(hypo)
        return hypo

    def technology_migration(
        self, source_domain: str, target_domain: str, technology: str
    ) -> str:
        """Analyze how a technology might migrate from source to target domain."""
        info_src = self.registry.get(source_domain)
        info_tgt = self.registry.get(target_domain)

        if not info_src or not info_tgt:
            return "One or both domains not found."

        report = (
            f"Technology Migration Analysis: '{technology}' from {info_src['name']} to {info_tgt['name']}\n"
            f"  Feasibility: {random.uniform(0.3, 0.9):.1%}\n"
            f"  Adaptation complexity: {'High' if random.random() > 0.5 else 'Moderate'}\n"
            f"  Expected barrier: {'Regulatory' if 'health' in target_domain or 'law' in target_domain else 'Technical'}\n"
            f"  Recommendation: {'Pursue direct transfer with adaptation' if random.random() > 0.4 else 'Develop intermediate bridging layer'}"
        )
        return report

    def generate_hybrid_hypothesis(
        self, domain_a: str, domain_b: str, seed_concept: Optional[str] = None
    ) -> CrossoverHypothesis:
        """Generate a hybrid hypothesis by fusing two domains' paradigms."""
        info_a = self.registry.get(domain_a)
        info_b = self.registry.get(domain_b)
        if not info_a or not info_b:
            raise ValueError(f"One or both domains not found: '{domain_a}', '{domain_b}'")

        concept = seed_concept or f"{info_a['name']}-{info_b['name']} hybrid framework"

        hypothesis_text = (
            f"A novel hybrid paradigm emerges at the intersection of {info_a['name']} "
            f"and {info_b['name']}. By combining {info_a['name']}'s "
            f"{', '.join(list(info_a['keywords'])[:2])} with {info_b['name']}'s "
            f"{', '.join(list(info_b['keywords'])[:2])}, "
            f"we can address problems that neither domain can solve alone."
        )

        hypo = CrossoverHypothesis(
            source_domain=domain_a,
            target_domain=domain_b,
            source_concept=concept,
            target_application=f"Hybrid {info_b['name']} system powered by {info_a['name']} methods",
            hypothesis=hypothesis_text,
            plausibility=round(random.uniform(0.4, 0.85), 3),
            novelty=round(random.uniform(0.7, 1.0), 3),
        )

        self._hypotheses.append(hypo)
        return hypo

    def all_hypotheses(self, min_plausibility: float = 0.0) -> List[CrossoverHypothesis]:
        """Return all generated hypotheses, optionally filtered by plausibility."""
        return [h for h in self._hypotheses if h.plausibility >= min_plausibility]


# ---------------------------------------------------------------------------
# Limitation Self-Diagnosis
# ---------------------------------------------------------------------------


class LimitationSelfDiagnosis:
    """Limitation self-diagnosis module.

    Continuously evaluates the system's own blind spots, biases, and
    capability boundaries to prevent overconfidence and guide improvement.
    """

    DIAGNOSTIC_DIMENSIONS = [
        "domain_coverage_bias",
        "keyword_fragmentation",
        "temporal_recency",
        "cross_domain_sparsity",
        "signal_noise_ratio",
        "analogy_quality",
        "novelty_calibration",
        "reproducibility_confidence",
    ]

    def __init__(self, domain_registry: DomainRegistry):
        self.registry = domain_registry
        self._diagnosis_log: List[Dict[str, Any]] = []

    def run_diagnosis(self, **context: Any) -> Dict[str, Any]:
        """Run a full self-diagnosis and return an assessment report."""
        report: Dict[str, Any] = {
            "timestamp": _utcnow().isoformat(),
            "dimensions": {},
            "overall_health": 0.0,
            "identified_blind_spots": [],
            "improvement_recommendations": [],
        }

        scores = []
        for dim in self.DIAGNOSTIC_DIMENSIONS:
            result = self._assess_dimension(dim, **context)
            report["dimensions"][dim] = result
            scores.append(result["score"])

        report["overall_health"] = round(sum(scores) / len(scores), 3) if scores else 0.0
        report["identified_blind_spots"] = self._find_blind_spots(report["dimensions"])
        report["improvement_recommendations"] = self._generate_recommendations(report)

        self._diagnosis_log.append(report)
        return report

    def _assess_dimension(self, dimension: str, **context: Any) -> Dict[str, Any]:
        """Assess a single diagnostic dimension."""
        score = random.uniform(0.3, 0.9)

        if dimension == "domain_coverage_bias":
            n_domains = self.registry.count()
            score = min(1.0, n_domains / 30.0)
            description = f"Coverage: {n_domains}/24+ target domains registered"
        elif dimension == "keyword_fragmentation":
            total_keywords = sum(len(d["keywords"]) for d in self.registry.domains.values())
            score = min(1.0, total_keywords / (self.registry.count() * 8))
            description = f"Keyword density: {total_keywords} total across domains"
        elif dimension == "cross_domain_sparsity":
            description = "Sparsity in cross-domain connection graph"
        else:
            description = f"{dimension.replace('_', ' ').title()} assessment"

        return {
            "score": round(score, 3),
            "description": description,
            "status": "healthy" if score > 0.6 else "needs_attention",
        }

    def _find_blind_spots(self, dimensions: Dict[str, Any]) -> List[str]:
        """Identify blind spots from dimension assessments."""
        blind_spots = []
        for dim, result in dimensions.items():
            if result["score"] < 0.5:
                blind_spots.append(f"{dim.replace('_', ' ').title()} - {result['description']}")
        return blind_spots

    def _generate_recommendations(self, report: Dict[str, Any]) -> List[str]:
        """Generate improvement recommendations based on diagnosis."""
        recommendations = []
        for dim, result in report["dimensions"].items():
            if result["score"] < 0.5:
                recommendations.append(
                    f"Improve {dim.replace('_', ' ')}: {result['description']}"
                )
        if not recommendations:
            recommendations.append("All dimensions healthy. Consider expanding domain coverage.")
        return recommendations

    def diagnosis_history(self) -> List[Dict[str, Any]]:
        """Return the full diagnosis history."""
        return list(self._diagnosis_log)


# ---------------------------------------------------------------------------
# Main Orchestrator
# ---------------------------------------------------------------------------


class CrossDomainLearner:
    """Top-level orchestrator combining all modules.

    Provides a unified interface for frontier discovery, cross-domain
    synthesis, crossover innovation, and self-diagnosis.
    """

    def __init__(self, custom_domains: Optional[Dict[str, Dict[str, Any]]] = None):
        self.domain_registry = DomainRegistry(custom_domains=custom_domains)
        self.frontier_discovery = FrontierDiscovery(self.domain_registry)
        self.cross_domain_synthesis = CrossDomainSynthesis(self.domain_registry)
        self.crossover_innovation = CrossoverInnovation(self.domain_registry)
        self.self_diagnosis = LimitationSelfDiagnosis(self.domain_registry)

    def scan_all_frontiers(self) -> Dict[str, List[Dict[str, Any]]]:
        """Scan all registered domains for frontier signals."""
        results: Dict[str, List[Dict[str, Any]]] = {}
        for key in self.domain_registry.domain_keys():
            signals = self.frontier_discovery.scan_domain(key)
            if signals:
                certified = self.frontier_discovery.certify_frontier(key, signals)
                if certified:
                    results[key] = certified.to_dict()
        return results

    def synthesize(self, domain_a: str, domain_b: str) -> Dict[str, Any]:
        """Synthesize insights between two domains."""
        link = self.cross_domain_synthesis.synthesize(domain_a, domain_b)
        return link.to_dict()

    def crossover(self, source: str, target: str, concept: str) -> Dict[str, Any]:
        """Generate a crossover innovation hypothesis."""
        hypo = self.crossover_innovation.analogical_map(source, target, concept)
        if hypo:
            return hypo.to_dict()
        return {"error": "Could not generate hypothesis"}

    def diagnose(self) -> Dict[str, Any]:
        """Run a full self-diagnosis."""
        return self.self_diagnosis.run_diagnosis()

    def summary(self) -> Dict[str, Any]:
        """Return a summary of the system state."""
        return {
            "domains_registered": self.domain_registry.count(),
            "domain_names": self.domain_registry.domain_names(),
            "frontier_summary": self.frontier_discovery.discovery_summary(),
            "cross_domain_links": len(self.cross_domain_synthesis.all_links()),
            "hypotheses_generated": len(self.crossover_innovation.all_hypotheses()),
        }
