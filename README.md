# Cross-Domain Learner

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![arXiv](https://img.shields.io/badge/arXiv-cs.AI-red.svg)](https://arxiv.org)
[![GitHub Repo](https://img.shields.io/badge/GitHub-cross--domain--learner-181717?logo=github)](https://github.com/596600892/cross-domain-learner)

An **AI-driven engine** for frontier discovery and cross-domain innovation synthesis across **24+ scientific and technical domains**. The Cross-Domain Learner systematically detects emerging research frontiers, discovers latent connections between disparate fields, generates crossover innovation hypotheses, and continuously evolves its own understanding through self-diagnosis.

---

## Table of Contents

- [Why Cross-Domain Learner?](#why-cross-domain-learner)
- [Architecture](#architecture)
- [Registered Domains](#registered-domains)
- [Quick Start](#quick-start)
- [API Reference](#api-reference)
  - [CrossDomainLearner](#crossdomainlearner)
  - [DomainRegistry](#domainregistry)
  - [FrontierDiscovery](#frontierdiscovery)
  - [CrossDomainSynthesis](#crossdomainsynthesis)
  - [CrossoverInnovation](#crossoverinnovation)
  - [LimitationSelfDiagnosis](#limitationselfdiagnosis)
  - [GitHubToolDiscovery](#githubtooldiscovery)
  - [SelfEvolution](#selfevolution)
- [Examples](#examples)
- [Testing](#testing)
- [License](#license)

---

## Why Cross-Domain Learner?

> _"The most important discoveries will come at the intersections of disciplines."_

Breakthrough innovations rarely emerge from within a single field. The greatest advances -- from CRISPR (biology + chemistry) to transformers (NLP + neuroscience) to quantum error correction (physics + CS) -- happen when ideas migrate across disciplinary boundaries.

**Cross-Domain Learner** is a systematic framework designed to:

1. **Scan** 24+ domains for emerging frontier signals
2. **Certify** frontiers through a rigorous 5-step process
3. **Synthesize** cross-domain connections and similarity matrices
4. **Generate** crossover innovation hypotheses via analogical mapping
5. **Self-diagnose** its own blind spots and limitations
6. **Evolve** continuously through automated daily cycles

---

## Architecture

```
                     +---------------------------+
                     |   CrossDomainLearner      |
                     |   (Orchestrator)          |
                     +-----------+---------------+
                                 |
            +--------------------+--------------------+
            |                    |                    |
   +--------v--------+  +-------v--------+  +-------v--------+
   |   Domain        |  |  Frontier      |  |  Cross-Domain  |
   |   Registry      |  |  Discovery     |  |  Synthesis     |
   |   (24+ domains) |  |  (5 signals,   |  |  (similarity   |
   |                 |  |   5-step cert) |  |   matrix,      |
   |                 |  |                |  |   insights)    |
   +-----------------+  +----------------+  +----------------+
            |                    |                    |
   +--------v--------+  +-------v--------+  +-------v--------+
   |  Crossover      |  |  Limitation    |  |  Self-         |
   |  Innovation     |  |  Self-         |  |  Evolution     |
   |  (analogical    |  |  Diagnosis     |  |  (daily cycle) |
   |   mapping,      |  +----------------+  +----------------+
   |   migration)    |
   +-----------------+
            |
   +--------v--------+
   |  GitHub Tool    |
   |  Discovery      |
   |  (4-dim eval)   |
   +-----------------+
```

### Detection Pipeline

```
Domain Input
    |
    v
[1] Signal Detection (5 signals)
    | - Publication velocity
    | - Citation infection
    | - Funding momentum
    | - Talent inflow
    | - Practical disruption
    v
[2] Frontier Certification (5 steps)
    | - Novelty confirmation
    | - Reproducibility check
    | - Community consensus
    | - Scalability assessment
    | - Impact projection
    v
[3] Cross-Domain Synthesis
    | - Keyword overlap analysis
    | - Tag proximity
    | - Innovation potential scoring
    v
[4] Crossover Innovation
    | - Analogical structure mapping
    | - Technology migration analysis
    | - Hybrid hypothesis generation
    v
[5] Self-Diagnosis & Evolution
```

---

## Registered Domains

The system currently covers **24 domains** spanning STEM, social sciences, and humanities:

| # | Domain Key | Display Name | Keywords |
|---|-----------|-------------|----------|
| 1 | `ai_ml` | AI/ML | machine learning, deep learning, neural network, transformer, LLM |
| 2 | `robotics` | Robotics | autonomous, manipulation, perception, SLAM, robot |
| 3 | `biotech` | Biotechnology | CRISPR, genomics, synthetic biology, drug discovery |
| 4 | `space` | Space Science | astrophysics, space exploration, satellite, propulsion |
| 5 | `energy` | Energy | renewable energy, battery, fusion, solar, energy storage |
| 6 | `quantum` | Quantum Computing | quantum computing, error correction, QML, qubit |
| 7 | `neuroscience` | Neuroscience | brain-computer interface, neural decoding, connectomics |
| 8 | `materials` | Materials Science | metamaterials, 2D materials, graphene, nanomaterials |
| 9 | `geopolitics` | Geopolitics | international relations, conflict prediction, strategy |
| 10 | `economics` | Economics | behavioral economics, econometrics, market design |
| 11 | `demographics` | Demographics | population dynamics, migration, urbanization |
| 12 | `education` | Education | personalized learning, learning analytics, edtech |
| 13 | `climate` | Climate Science | climate modeling, carbon capture, emissions tracking |
| 14 | `finance` | Finance | quantitative finance, algorithmic trading, risk modeling |
| 15 | `health` | Health & Medicine | digital health, medical imaging, precision medicine |
| 16 | `philosophy` | Philosophy | AI ethics, epistemology, philosophy of science |
| 17 | `law` | Law & Jurisprudence | AI law, legal analytics, computational law, smart contracts |
| 18 | `sociology` | Sociology | social network analysis, computational sociology |
| 19 | `arts` | Arts & Creativity | generative art, computational creativity, music AI |
| 20 | `cybersecurity` | Cybersecurity | adversarial ML, cryptography, zero trust |
| 21 | `agriculture` | Agriculture | precision agriculture, crop modeling, agri-robotics |
| 22 | `sports` | Sports Science | sports analytics, biomechanics, performance modeling |
| 23 | `media` | Media & Communication | recommendation, computational journalism, misinformation |
| 24 | `psychology` | Psychology | computational psychology, behavioral modeling, affective computing |

---

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/596600892/cross-domain-learner.git
cd cross-domain-learner

# Install dependencies
pip install -r requirements.txt

# Install the package (optional)
pip install -e .
```

### Basic Usage

```python
from cross_domain_learner import CrossDomainLearner

# Initialize the learner (auto-registers all 24+ domains)
learner = CrossDomainLearner()

# List all registered domains
for domain in learner.domain_registry.domain_names():
    print(f"- {domain}")

# Scan for frontier signals in a domain
signals = learner.frontier_discovery.scan_domain("quantum")
certified = learner.frontier_discovery.certify_frontier("quantum", signals)
print(f"Frontier confidence: {certified.overall_confidence}")

# Synthesize insights between two domains
link = learner.synthesize("ai_ml", "neuroscience")
print(f"Similarity: {link['similarity_score']}")
print(f"Innovation potential: {link['innovation_potential']}")

# Generate a crossover innovation hypothesis
hypo = learner.crossover("quantum", "materials", "quantum entanglement")
print(f"Hypothesis: {hypo['hypothesis']}")

# Run a self-diagnosis
diagnosis = learner.diagnose()
print(f"System health: {diagnosis['overall_health']}")
```

### CLI Usage

```bash
# List all registered domains
cross-domain-learner --list-domains

# Run a frontier scan across all domains
cross-domain-learner --scan

# Synthesize between two domains
cross-domain-learner --synthesize ai_ml neuroscience

# Show version
cross-domain-learner --version
```

---

## API Reference

### CrossDomainLearner

The top-level orchestrator combining all modules.

```python
learner = CrossDomainLearner(custom_domains=None)
```

**Methods:**

| Method | Description | Returns |
|--------|-------------|---------|
| `scan_all_frontiers()` | Scan all domains for frontier signals | `Dict[str, Any]` |
| `synthesize(domain_a, domain_b)` | Synthesize insights between two domains | `Dict[str, Any]` |
| `crossover(source, target, concept)` | Generate crossover hypothesis | `Dict[str, Any]` |
| `diagnose()` | Run self-diagnosis | `Dict[str, Any]` |
| `summary()` | System state summary | `Dict[str, Any]` |

**Properties:**

| Property | Description |
|----------|-------------|
| `.domain_registry` | `DomainRegistry` instance |
| `.frontier_discovery` | `FrontierDiscovery` instance |
| `.cross_domain_synthesis` | `CrossDomainSynthesis` instance |
| `.crossover_innovation` | `CrossoverInnovation` instance |
| `.self_diagnosis` | `LimitationSelfDiagnosis` instance |

---

### DomainRegistry

Manages domain metadata, lookup, and similarity computation.

```python
registry = DomainRegistry(custom_domains=None)
```

| Method | Description |
|--------|-------------|
| `register(key, config)` | Register a new domain |
| `lookup(name_or_key)` | Resolve name or key to registry key |
| `get(name_or_key)` | Get full domain metadata |
| `list_domains()` | List all domain metadata |
| `domain_names()` | List all display names |
| `domain_keys()` | List all keys |
| `count()` | Number of registered domains |
| `keyword_overlap(a, b)` | Keyword overlap coefficient (0-1) |
| `top_similar_domains(domain, k)` | Top-k most similar domains |

---

### FrontierDiscovery

Detects emerging frontiers using 5 signals, certified through 5 steps.

```python
discovery = FrontierDiscovery(domain_registry)
```

| Method | Description |
|--------|-------------|
| `scan_domain(domain)` | Detect frontier signals (returns list of `FrontierSignal`) |
| `certify_frontier(domain, signals)` | Run 5-step certification (returns `CertifiedFrontier`) |
| `get_certified_frontiers(domain=None)` | Get certified frontiers |
| `discovery_summary()` | Summary of all discoveries |

**Signal Types:** `publication_velocity`, `citation_infection`, `funding_momentum`, `talent_inflow`, `practical_disruption`

**Certification Steps:** `novelty_confirmation`, `reproducibility_check`, `community_consensus`, `scalability_assessment`, `impact_projection`

---

### CrossDomainSynthesis

Finds conceptual bridges between domains.

```python
synthesis = CrossDomainSynthesis(domain_registry)
```

| Method | Description |
|--------|-------------|
| `synthesize(domain_a, domain_b)` | Create cross-domain link |
| `all_links()` | All synthesized links |
| `similarity_matrix(domains=None)` | Pairwise similarity matrix |
| `highest_potential_pairs(k)` | Top-k by innovation potential |

---

### CrossoverInnovation

Generates crossover innovation hypotheses.

```python
innovation = CrossoverInnovation(domain_registry)
```

| Method | Description |
|--------|-------------|
| `analogical_map(src, tgt, concept)` | Structure-mapping analogy |
| `technology_migration(src, tgt, tech)` | Migration path analysis |
| `generate_hybrid_hypothesis(a, b, seed)` | Hybrid paradigm hypothesis |
| `all_hypotheses(min_plausibility=0)` | All generated hypotheses |

---

### LimitationSelfDiagnosis

Self-evaluation of system blind spots.

```python
diagnosis = LimitationSelfDiagnosis(domain_registry)
```

| Method | Description |
|--------|-------------|
| `run_diagnosis(**context)` | Full diagnosis report |
| `diagnosis_history()` | All past diagnoses |

**Dimensions:** `domain_coverage_bias`, `keyword_fragmentation`, `temporal_recency`, `cross_domain_sparsity`, `signal_noise_ratio`, `analogy_quality`, `novelty_calibration`, `reproducibility_confidence`

---

### GitHubToolDiscovery

Discovers and evaluates GitHub repositories per domain.

```python
ghtd = GitHubToolDiscovery(token=None, min_stars=10)
```

| Method | Description |
|--------|-------------|
| `discover_for_domain(domain, keywords, max_results)` | Discover repos for a domain |
| `discover_all_domains(domain_keywords, max_per_domain)` | Multi-domain discovery |
| `top_repos(domain, top_k)` | Top-k repos for a domain |
| `top_across_all(top_k)` | Top-k across all domains |
| `summary()` | Evaluation summary |

**4-Dimensional Evaluation:** `code_quality`, `maintenance`, `relevance`, `community`

---

### SelfEvolution

Orchestrates daily evolution cycles.

```python
evolution = SelfEvolution(learner)
```

| Method | Description |
|--------|-------------|
| `run_cycle()` | Execute one full evolution cycle |
| `run_daily(days)` | Simulate multiple daily cycles |
| `history()` | All past cycles |
| `latest_cycle()` | Most recent cycle |
| `evolution_summary()` | Activity summary |

---

## Examples

### Full Example

Run the complete demonstration:

```bash
python examples/run_learner.py
```

This script demonstrates:

1. Initializing the learner with 24+ domains
2. Frontier discovery across AI/ML, quantum, biotech, and climate
3. Cross-domain synthesis between 6 pairs of domains
4. Crossover innovation with analogical mapping and hybrid hypotheses
5. Limitation self-diagnosis with blind spot detection
6. Self-evolution cycle execution
7. GitHub tool discovery and 4-dimension evaluation
8. Full system summary

### Programmatic Example

```python
from cross_domain_learner import CrossDomainLearner
from cross_domain_learner.self_evolution import SelfEvolution

# Initialize
learner = CrossDomainLearner()

# Run a full evolution cycle
evolution = SelfEvolution(learner)
cycle = evolution.run_cycle()

# View insights
for insight in cycle.new_insights:
    print(f"  - {insight}")

# Check for blind spots
diagnosis = learner.diagnose()
if diagnosis["identified_blind_spots"]:
    print("Blind spots detected:")
    for spot in diagnosis["identified_blind_spots"]:
        print(f"  - {spot}")
```

---

## Testing

Run the test suite:

```bash
python -m pytest tests/ -v

# Or with unittest directly
python -m unittest discover tests/ -v
```

The test suite covers:

- **DomainRegistry**: registration, lookup, similarity (10 tests)
- **FrontierDiscovery**: signal detection, 5-step certification (10 tests)
- **CrossDomainSynthesis**: synthesis, similarity matrix (9 tests)
- **CrossoverInnovation**: analogical mapping, hybrid hypotheses (10 tests)
- **LimitationSelfDiagnosis**: diagnosis pipeline (5 tests)
- **CrossDomainLearner**: orchestration, integration (7 tests)
- **GitHubToolDiscovery**: evaluation, scoring (9 tests)
- **SelfEvolution**: cycles, history (9 tests)
- **DataClasses**: serialization, auto-ID (5 tests)

Total: **74+ unit tests** covering all modules.

---

## License

MIT License. See [LICENSE](LICENSE) for details.

Copyright (c) 2026 Cross-Domain Learner Contributors

---

*Built for the frontiers of human knowledge.*
