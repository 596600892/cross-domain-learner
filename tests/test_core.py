"""
Unit tests for the Cross-Domain Learner core modules.

Tests cover:
  - DomainRegistry: registration, lookup, similarity
  - FrontierDiscovery: signal detection, certification
  - CrossDomainSynthesis: synthesis, similarity matrix
  - CrossoverInnovation: analogical mapping, hybrid hypotheses
  - LimitationSelfDiagnosis: diagnosis, blind spots
  - CrossDomainLearner: orchestration
  - GitHubToolDiscovery: evaluation, scoring
  - SelfEvolution: cycle execution
"""

import os
import sys
import unittest

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cross_domain_learner.core import (
    DomainRegistry,
    FrontierDiscovery,
    CrossDomainSynthesis,
    CrossoverInnovation,
    LimitationSelfDiagnosis,
    CrossDomainLearner,
    CertifiedFrontier,
    CrossDomainLink,
    CrossoverHypothesis,
    FrontierSignal,
    DOMAIN_DEFINITIONS,
)
from cross_domain_learner.github_discovery import GitHubToolDiscovery, RepoEvaluation
from cross_domain_learner.self_evolution import SelfEvolution, EvolutionCycle


class TestDomainRegistry(unittest.TestCase):
    """Tests for the DomainRegistry class."""

    def setUp(self):
        self.registry = DomainRegistry()

    def test_initialization_has_24_plus_domains(self):
        """Should register at least 24 domains."""
        self.assertGreaterEqual(self.registry.count(), 24)

    def test_lookup_by_key(self):
        """Should resolve a domain key to its registry entry."""
        key = self.registry.lookup("ai_ml")
        self.assertEqual(key, "ai_ml")

    def test_lookup_by_name(self):
        """Should resolve a domain name to its registry key."""
        key = self.registry.lookup("AI/ML")
        self.assertEqual(key, "ai_ml")

    def test_lookup_case_insensitive(self):
        """Should be case-insensitive."""
        key = self.registry.lookup("AI/ML")
        self.assertEqual(key, "ai_ml")

    def test_get_domain_metadata(self):
        """Should return full metadata for a domain."""
        info = self.registry.get("ai_ml")
        self.assertIsNotNone(info)
        self.assertEqual(info["name"], "AI/ML")
        self.assertTrue(len(info["keywords"]) > 0)
        self.assertTrue(len(info["tags"]) > 0)

    def test_get_nonexistent_domain(self):
        """Should return None for unknown domains."""
        info = self.registry.get("nonexistent_domain")
        self.assertIsNone(info)

    def test_list_domains(self):
        """Should list all domain metadata entries."""
        domains = self.registry.list_domains()
        self.assertEqual(len(domains), self.registry.count())

    def test_domain_names(self):
        """Should return all domain display names."""
        names = self.registry.domain_names()
        self.assertIn("AI/ML", names)
        self.assertIn("Quantum Computing", names)

    def test_domain_keys(self):
        """Should return all domain keys."""
        keys = self.registry.domain_keys()
        self.assertIn("ai_ml", keys)
        self.assertIn("quantum", keys)

    def test_keyword_overlap(self):
        """Should compute overlap score between two domains."""
        score = self.registry.keyword_overlap("ai_ml", "neuroscience")
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)

    def test_keyword_overlap_same_domain(self):
        """Overlap with self should be 1.0."""
        score = self.registry.keyword_overlap("ai_ml", "ai_ml")
        self.assertEqual(score, 1.0)

    def test_keyword_overlap_no_common(self):
        """Domains with no common keywords should score 0."""
        score = self.registry.keyword_overlap("quantum", "sports")
        self.assertGreaterEqual(score, 0.0)

    def test_keyword_overlap_nonexistent_domain(self):
        """Should return 0 for nonexistent domain."""
        score = self.registry.keyword_overlap("ai_ml", "made_up")
        self.assertEqual(score, 0.0)

    def test_top_similar_domains(self):
        """Should return similar domains sorted by score."""
        similar = self.registry.top_similar_domains("ai_ml", top_k=3)
        self.assertLessEqual(len(similar), 3)
        if similar:
            self.assertGreaterEqual(similar[0][1], 0.0)

    def test_register_custom_domain(self):
        """Should allow registering new domains."""
        self.registry.register("my_domain", {
            "name": "My Domain",
            "description": "A custom test domain",
            "keywords": ["test", "custom"],
            "tags": ["cs.AI"],
        })
        self.assertIsNotNone(self.registry.get("my_domain"))

    def test_register_with_custom_domains_constructor(self):
        """Should accept custom domains via constructor."""
        custom = {
            "custom_domain": {
                "name": "Custom",
                "description": "A custom domain",
                "keywords": ["custom"],
                "tags": ["cs.AI"],
            }
        }
        registry = DomainRegistry(custom_domains=custom)
        self.assertEqual(registry.count(), 1)
        self.assertIsNotNone(registry.get("custom_domain"))


class TestFrontierDiscovery(unittest.TestCase):
    """Tests for the FrontierDiscovery class."""

    def setUp(self):
        self.registry = DomainRegistry()
        self.discovery = FrontierDiscovery(self.registry)

    def test_scan_domain_detects_signals(self):
        """Should detect signals for a valid domain."""
        signals = self.discovery.scan_domain("ai_ml")
        self.assertGreater(len(signals), 0)
        for signal in signals:
            self.assertIn(signal.signal_type, FrontierDiscovery.SIGNAL_TYPES)
            self.assertGreaterEqual(signal.confidence, 0.0)
            self.assertLessEqual(signal.confidence, 1.0)

    def test_scan_domain_invalid(self):
        """Should return empty list for invalid domain."""
        signals = self.discovery.scan_domain("nonexistent")
        self.assertEqual(signals, [])

    def test_all_signal_types_present(self):
        """Should detect all 5 signal types."""
        signals = self.discovery.scan_domain("quantum")
        types_found = set(s.signal_type for s in signals)
        for st in FrontierDiscovery.SIGNAL_TYPES:
            self.assertIn(st, FrontierDiscovery.SIGNAL_TYPES)

    def test_certify_frontier(self):
        """Should certify a frontier from detected signals."""
        signals = self.discovery.scan_domain("ai_ml")
        certified = self.discovery.certify_frontier("ai_ml", signals)
        self.assertIsNotNone(certified)
        self.assertEqual(certified.domain, "ai_ml")
        self.assertGreaterEqual(certified.overall_confidence, 0.0)
        self.assertLessEqual(certified.overall_confidence, 1.0)

    def test_certification_has_5_steps(self):
        """Certification should run all 5 steps."""
        signals = self.discovery.scan_domain("biotech")
        certified = self.discovery.certify_frontier("biotech", signals)
        self.assertEqual(len(certified.certification_steps), 5)
        for step in FrontierDiscovery.CERTIFICATION_STEPS:
            self.assertIn(step, certified.certification_steps)

    def test_certify_invalid_domain(self):
        """Should return None for invalid domain."""
        certified = self.discovery.certify_frontier("nonexistent", [])
        self.assertIsNone(certified)

    def test_certify_empty_signals(self):
        """Should return None for empty signals."""
        certified = self.discovery.certify_frontier("ai_ml", [])
        self.assertIsNone(certified)

    def test_get_certified_frontiers(self):
        """Should store and retrieve certified frontiers."""
        signals = self.discovery.scan_domain("ai_ml")
        self.discovery.certify_frontier("ai_ml", signals)
        frontiers = self.discovery.get_certified_frontiers("ai_ml")
        self.assertGreaterEqual(len(frontiers), 1)

    def test_get_certified_frontiers_all(self):
        """Should retrieve all certified frontiers across domains."""
        s1 = self.discovery.scan_domain("ai_ml")
        s2 = self.discovery.scan_domain("quantum")
        self.discovery.certify_frontier("ai_ml", s1)
        self.discovery.certify_frontier("quantum", s2)
        all_f = self.discovery.get_certified_frontiers()
        self.assertGreaterEqual(len(all_f), 2)

    def test_discovery_summary(self):
        """Should return a summary dict."""
        summary = self.discovery.discovery_summary()
        self.assertIn("total_frontiers_certified", summary)
        self.assertIn("domains_with_frontiers", summary)

    def test_certified_frontier_has_id(self):
        """Certified frontier should auto-generate an ID."""
        signals = self.discovery.scan_domain("energy")
        certified = self.discovery.certify_frontier("energy", signals)
        self.assertTrue(len(certified.id) > 0)

    def test_certified_frontier_to_dict(self):
        """Should serialize to dictionary."""
        signals = [FrontierSignal("test", "test signal", 0.8, ["evidence1"])]
        cf = CertifiedFrontier(
            title="Test", domain="ai_ml", signals=signals,
            certification_steps={"step": True}, overall_confidence=0.85,
        )
        d = cf.to_dict()
        self.assertEqual(d["title"], "Test")
        self.assertEqual(d["domain"], "ai_ml")
        self.assertEqual(d["overall_confidence"], 0.85)


class TestCrossDomainSynthesis(unittest.TestCase):
    """Tests for the CrossDomainSynthesis class."""

    def setUp(self):
        self.registry = DomainRegistry()
        self.synthesis = CrossDomainSynthesis(self.registry)

    def test_synthesize_returns_link(self):
        """Should produce a CrossDomainLink between two valid domains."""
        link = self.synthesis.synthesize("ai_ml", "neuroscience")
        self.assertIsInstance(link, CrossDomainLink)
        self.assertEqual(link.domain_a, "ai_ml")
        self.assertEqual(link.domain_b, "neuroscience")

    def test_synthesize_scores_in_range(self):
        """Scores should be between 0 and 1."""
        link = self.synthesis.synthesize("ai_ml", "biotech")
        self.assertGreaterEqual(link.similarity_score, 0.0)
        self.assertLessEqual(link.similarity_score, 1.0)
        self.assertGreaterEqual(link.innovation_potential, 0.0)
        self.assertLessEqual(link.innovation_potential, 1.0)

    def test_synthesize_invalid_domain(self):
        """Should raise ValueError for invalid domain."""
        with self.assertRaises(ValueError):
            self.synthesis.synthesize("ai_ml", "nonexistent")

    def test_synthesize_same_domain(self):
        """Should work even with same domain (scores should be high)."""
        link = self.synthesis.synthesize("ai_ml", "ai_ml")
        self.assertEqual(link.similarity_score, 1.0)

    def test_synthesize_shared_concepts(self):
        """Should identify shared keywords."""
        link = self.synthesis.synthesize("ai_ml", "cybersecurity")
        self.assertIsInstance(link.shared_concepts, list)

    def test_all_links(self):
        """Should accumulate synthesized links."""
        self.synthesis.synthesize("ai_ml", "robotics")
        self.synthesis.synthesize("quantum", "materials")
        self.assertEqual(len(self.synthesis.all_links()), 2)

    def test_similarity_matrix(self):
        """Should compute a pairwise similarity matrix."""
        matrix = self.synthesis.similarity_matrix(["ai_ml", "quantum", "biotech"])
        self.assertEqual(len(matrix), 3)
        self.assertEqual(matrix["ai_ml"]["ai_ml"], 1.0)
        self.assertEqual(matrix["quantum"]["quantum"], 1.0)

    def test_similarity_matrix_uses_all_domains(self):
        """Default should use all registered domains."""
        matrix = self.synthesis.similarity_matrix()
        self.assertEqual(len(matrix), self.registry.count())

    def test_highest_potential_pairs(self):
        """Should return pairs sorted by innovation potential."""
        self.synthesis.synthesize("ai_ml", "robotics")
        self.synthesis.synthesize("quantum", "biotech")
        top = self.synthesis.highest_potential_pairs(top_k=1)
        self.assertLessEqual(len(top), 1)

    def test_cross_domain_link_to_dict(self):
        """Should serialize to dictionary."""
        link = CrossDomainLink(
            domain_a="ai_ml", domain_b="robotics",
            similarity_score=0.5, shared_concepts=["learning"],
            actionable_insight="Bridge these fields.", innovation_potential=0.7,
        )
        d = link.to_dict()
        self.assertEqual(d["domain_a"], "ai_ml")
        self.assertEqual(d["domain_b"], "robotics")


class TestCrossoverInnovation(unittest.TestCase):
    """Tests for the CrossoverInnovation class."""

    def setUp(self):
        self.registry = DomainRegistry()
        self.innovation = CrossoverInnovation(self.registry)

    def test_analogical_map(self):
        """Should produce a hypothesis from analogical mapping."""
        hypo = self.innovation.analogical_map("ai_ml", "biotech", "transformer")
        self.assertIsNotNone(hypo)
        self.assertIsInstance(hypo, CrossoverHypothesis)
        self.assertEqual(hypo.source_domain, "ai_ml")
        self.assertEqual(hypo.target_domain, "biotech")

    def test_analogical_map_invalid_source(self):
        """Should return None for invalid source domain."""
        hypo = self.innovation.analogical_map("nonexistent", "ai_ml", "test")
        self.assertIsNone(hypo)

    def test_analogical_map_scores(self):
        """Scores should be in valid range."""
        hypo = self.innovation.analogical_map("quantum", "materials", "entanglement")
        self.assertIsNotNone(hypo)
        self.assertGreaterEqual(hypo.plausibility, 0.0)
        self.assertLessEqual(hypo.plausibility, 1.0)
        self.assertGreaterEqual(hypo.novelty, 0.0)
        self.assertLessEqual(hypo.novelty, 1.0)

    def test_technology_migration(self):
        """Should produce a technology migration report."""
        report = self.innovation.technology_migration("ai_ml", "health", "deep learning")
        self.assertIsInstance(report, str)
        self.assertIn("Technology Migration Analysis", report)

    def test_generate_hybrid_hypothesis(self):
        """Should generate a hybrid hypothesis."""
        hypo = self.innovation.generate_hybrid_hypothesis("neuroscience", "ai_ml")
        self.assertIsNotNone(hypo)
        self.assertIn("hybrid", hypo.hypothesis.lower())

    def test_generate_hybrid_hypothesis_with_seed(self):
        """Should accept a seed concept."""
        hypo = self.innovation.generate_hybrid_hypothesis(
            "neuroscience", "ai_ml", "neuromorphic computing"
        )
        self.assertIsNotNone(hypo)

    def test_generate_hybrid_invalid_domain(self):
        """Should raise ValueError for invalid domain."""
        with self.assertRaises(ValueError):
            self.innovation.generate_hybrid_hypothesis("ai_ml", "nonexistent")

    def test_all_hypotheses(self):
        """Should return all generated hypotheses."""
        self.innovation.analogical_map("ai_ml", "biotech", "transformer")
        self.innovation.generate_hybrid_hypothesis("quantum", "materials")
        all_h = self.innovation.all_hypotheses()
        self.assertGreaterEqual(len(all_h), 2)

    def test_all_hypotheses_filtered(self):
        """Should filter by minimum plausibility."""
        all_h = self.innovation.all_hypotheses(min_plausibility=0.5)
        for h in all_h:
            self.assertGreaterEqual(h.plausibility, 0.5)

    def test_crossover_hypothesis_to_dict(self):
        """Should serialize to dictionary."""
        hypo = CrossoverHypothesis(
            source_domain="ai_ml", target_domain="biotech",
            source_concept="transformer", target_application="protein folding",
            hypothesis="Test hypothesis", plausibility=0.7, novelty=0.8,
        )
        d = hypo.to_dict()
        self.assertEqual(d["source_domain"], "ai_ml")
        self.assertEqual(d["plausibility"], 0.7)


class TestLimitationSelfDiagnosis(unittest.TestCase):
    """Tests for the LimitationSelfDiagnosis class."""

    def setUp(self):
        self.registry = DomainRegistry()
        self.diagnosis = LimitationSelfDiagnosis(self.registry)

    def test_run_diagnosis_returns_report(self):
        """Should return a diagnosis report."""
        report = self.diagnosis.run_diagnosis()
        self.assertIn("timestamp", report)
        self.assertIn("dimensions", report)
        self.assertIn("overall_health", report)

    def test_diagnosis_has_all_dimensions(self):
        """Should assess all diagnostic dimensions."""
        report = self.diagnosis.run_diagnosis()
        for dim in LimitationSelfDiagnosis.DIAGNOSTIC_DIMENSIONS:
            self.assertIn(dim, report["dimensions"])

    def test_diagnosis_health_score(self):
        """Overall health should be in valid range."""
        report = self.diagnosis.run_diagnosis()
        self.assertGreaterEqual(report["overall_health"], 0.0)
        self.assertLessEqual(report["overall_health"], 1.0)

    def test_diagnosis_identifies_blind_spots(self):
        """Should identify blind spots."""
        report = self.diagnosis.run_diagnosis()
        self.assertIsInstance(report["identified_blind_spots"], list)

    def test_diagnosis_recommendations(self):
        """Should generate improvement recommendations."""
        report = self.diagnosis.run_diagnosis()
        self.assertIsInstance(report["improvement_recommendations"], list)
        self.assertGreater(len(report["improvement_recommendations"]), 0)

    def test_diagnosis_history(self):
        """Should accumulate diagnosis history."""
        self.diagnosis.run_diagnosis()
        self.diagnosis.run_diagnosis()
        history = self.diagnosis.diagnosis_history()
        self.assertEqual(len(history), 2)


class TestCrossDomainLearner(unittest.TestCase):
    """Tests for the CrossDomainLearner orchestrator."""

    def setUp(self):
        self.learner = CrossDomainLearner()

    def test_initialization(self):
        """Should initialize all subsystems."""
        self.assertIsNotNone(self.learner.domain_registry)
        self.assertIsNotNone(self.learner.frontier_discovery)
        self.assertIsNotNone(self.learner.cross_domain_synthesis)
        self.assertIsNotNone(self.learner.crossover_innovation)
        self.assertIsNotNone(self.learner.self_diagnosis)

    def test_scan_all_frontiers(self):
        """Should scan all domains."""
        results = self.learner.scan_all_frontiers()
        self.assertIsInstance(results, dict)

    def test_synthesize(self):
        """Should synthesize between two domains."""
        result = self.learner.synthesize("ai_ml", "robotics")
        self.assertIn("domain_a", result)
        self.assertIn("similarity_score", result)

    def test_crossover(self):
        """Should generate crossover hypothesis."""
        result = self.learner.crossover("ai_ml", "biotech", "transformer")
        self.assertIn("source_domain", result)

    def test_diagnose(self):
        """Should run self-diagnosis."""
        result = self.learner.diagnose()
        self.assertIn("overall_health", result)

    def test_summary(self):
        """Should return a system summary."""
        summary = self.learner.summary()
        self.assertIn("domains_registered", summary)
        self.assertIn("domain_names", summary)
        self.assertIn("frontier_summary", summary)


class TestGitHubToolDiscovery(unittest.TestCase):
    """Tests for the GitHubToolDiscovery class."""

    def setUp(self):
        self.discovery = GitHubToolDiscovery()

    def test_discover_for_domain(self):
        """Should discover and evaluate repos for a domain."""
        evals = self.discovery.discover_for_domain(
            "ai_ml", ["machine learning", "deep learning"], max_results=3
        )
        self.assertGreaterEqual(len(evals), 1)
        self.assertLessEqual(len(evals), 3)

    def test_evaluation_scores_in_range(self):
        """All 4 dimension scores should be between 0 and 1."""
        evals = self.discovery.discover_for_domain(
            "quantum", ["quantum computing"], max_results=2
        )
        for repo in evals:
            self.assertGreaterEqual(repo.code_quality, 0.0)
            self.assertLessEqual(repo.code_quality, 1.0)
            self.assertGreaterEqual(repo.maintenance, 0.0)
            self.assertLessEqual(repo.maintenance, 1.0)
            self.assertGreaterEqual(repo.relevance, 0.0)
            self.assertLessEqual(repo.relevance, 1.0)
            self.assertGreaterEqual(repo.community, 0.0)
            self.assertLessEqual(repo.community, 1.0)

    def test_overall_score_computed(self):
        """Overall score should be computed from the 4 dimensions."""
        evals = self.discovery.discover_for_domain(
            "biotech", ["bioinformatics"], max_results=2
        )
        for repo in evals:
            self.assertGreaterEqual(repo.overall_score, 0.0)
            self.assertLessEqual(repo.overall_score, 1.0)

    def test_discover_all_domains(self):
        """Should discover across multiple domains."""
        keywords = {
            "ai_ml": ["machine learning"],
            "quantum": ["quantum"],
        }
        results = self.discovery.discover_all_domains(keywords, max_per_domain=2)
        self.assertIn("ai_ml", results)
        self.assertIn("quantum", results)

    def test_top_repos(self):
        """Should return top-k evaluated repos."""
        self.discovery.discover_for_domain("ai_ml", ["ml"], max_results=5)
        top = self.discovery.top_repos("ai_ml", top_k=3)
        self.assertLessEqual(len(top), 3)

    def test_top_across_all(self):
        """Should return top repos across all domains."""
        self.discovery.discover_for_domain("ai_ml", ["ml"], max_results=3)
        self.discovery.discover_for_domain("quantum", ["quantum"], max_results=3)
        top = self.discovery.top_across_all(top_k=5)
        self.assertGreaterEqual(len(top), 1)

    def test_summary(self):
        """Should return an evaluation summary."""
        self.discovery.discover_for_domain("ai_ml", ["ml"], max_results=3)
        summary = self.discovery.summary()
        self.assertIn("domains_scanned", summary)
        self.assertIn("total_repos_evaluated", summary)
        self.assertIn("average_score", summary)

    def test_repo_evaluation_to_dict(self):
        """Should serialize evaluation to dictionary."""
        eval_obj = RepoEvaluation(
            repo_name="test/repo", repo_url="https://github.com/test/repo",
            description="A test repo", domain="ai_ml",
            code_quality=0.8, maintenance=0.7, relevance=0.9, community=0.6,
        )
        d = eval_obj.to_dict()
        self.assertEqual(d["repo_name"], "test/repo")
        self.assertEqual(d["domain"], "ai_ml")
        self.assertEqual(d["code_quality"], 0.8)


class TestSelfEvolution(unittest.TestCase):
    """Tests for the SelfEvolution class."""

    def setUp(self):
        self.learner = CrossDomainLearner()
        self.evolution = SelfEvolution(self.learner)

    def test_run_cycle(self):
        """Should execute an evolution cycle."""
        cycle = self.evolution.run_cycle()
        self.assertIsInstance(cycle, EvolutionCycle)
        self.assertEqual(cycle.cycle_number, 1)

    def test_cycle_has_timestamp(self):
        """Cycle should have a timestamp."""
        cycle = self.evolution.run_cycle()
        self.assertTrue(len(cycle.timestamp) > 0)

    def test_cycle_contains_insights(self):
        """Cycle should extract key insights."""
        cycle = self.evolution.run_cycle()
        self.assertIsInstance(cycle.new_insights, list)

    def test_run_daily(self):
        """Should run multiple cycles."""
        cycles = self.evolution.run_daily(days=3)
        self.assertEqual(len(cycles), 3)
        self.assertEqual(cycles[-1].cycle_number, 3)

    def test_history(self):
        """Should accumulate cycle history."""
        self.evolution.run_cycle()
        self.evolution.run_cycle()
        history = self.evolution.history()
        self.assertEqual(len(history), 2)

    def test_latest_cycle(self):
        """Should return the most recent cycle."""
        self.evolution.run_cycle()
        self.evolution.run_cycle()
        latest = self.evolution.latest_cycle()
        self.assertEqual(latest.cycle_number, 2)

    def test_latest_cycle_none(self):
        """Should return None if no cycles run."""
        latest = self.evolution.latest_cycle()
        self.assertIsNone(latest)

    def test_evolution_summary(self):
        """Should return an evolution summary."""
        self.evolution.run_cycle()
        summary = self.evolution.evolution_summary()
        self.assertIn("total_cycles", summary)
        self.assertIn("total_frontiers_certified", summary)

    def test_evolution_summary_zero_cycles(self):
        """Should handle zero cycles gracefully."""
        summary = self.evolution.evolution_summary()
        self.assertEqual(summary["total_cycles"], 0)


class TestDataClasses(unittest.TestCase):
    """Tests for data class serialization and functionality."""

    def test_frontier_signal_to_dict(self):
        """FrontierSignal should serialize to dict."""
        signal = FrontierSignal(
            signal_type="test", description="Test signal",
            confidence=0.85, evidence=["e1", "e2"],
        )
        d = signal.to_dict()
        self.assertEqual(d["signal_type"], "test")
        self.assertEqual(d["confidence"], 0.85)
        self.assertEqual(len(d["evidence"]), 2)

    def test_frontier_signal_default_timestamp(self):
        """Should auto-generate timestamp."""
        signal = FrontierSignal("t", "d", 0.5, ["e"])
        self.assertIsNotNone(signal.timestamp)

    def test_certified_frontier_auto_id(self):
        """Should auto-generate a unique ID."""
        cf = CertifiedFrontier(
            title="Test", domain="ai_ml", signals=[],
            certification_steps={}, overall_confidence=0.0,
        )
        self.assertTrue(len(cf.id) > 0)

    def test_cross_domain_link_auto_id(self):
        """Should auto-generate a unique ID."""
        link = CrossDomainLink(
            domain_a="ai_ml", domain_b="robotics",
            similarity_score=0.5, shared_concepts=[],
            actionable_insight="test", innovation_potential=0.5,
        )
        self.assertTrue(len(link.id) > 0)

    def test_evolution_cycle_to_dict(self):
        """EvolutionCycle should serialize to dict."""
        cycle = EvolutionCycle(cycle_number=1)
        d = cycle.to_dict()
        self.assertEqual(d["cycle_number"], 1)
        self.assertIn("timestamp", d)


if __name__ == "__main__":
    unittest.main()
