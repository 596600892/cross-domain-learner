"""
GitHub tool discovery engine.

Searches GitHub for relevant repositories per domain and evaluates them
across 4 dimensions: code quality, maintenance, relevance, and community.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import logging
import os
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

UTC = datetime.timezone.utc


def _utcnow() -> datetime.datetime:
    """Return current UTC datetime (timezone-aware)."""
    return datetime.datetime.now(UTC)

logger = logging.getLogger(__name__)


@dataclass
class RepoEvaluation:
    """Evaluation results for a single GitHub repository."""

    repo_name: str
    repo_url: str
    description: str
    domain: str

    # 4-dimensional scores (0.0 to 1.0)
    code_quality: float
    maintenance: float
    relevance: float
    community: float

    overall_score: float = 0.0
    stars: int = 0
    forks: int = 0
    open_issues: int = 0
    last_updated: Optional[str] = None
    language: Optional[str] = None
    topics: List[str] = field(default_factory=list)
    evaluation_timestamp: str = field(default_factory=lambda: _utcnow().isoformat())
    id: str = ""

    def __post_init__(self):
        self.overall_score = round(
            (self.code_quality * 0.25
             + self.maintenance * 0.25
             + self.relevance * 0.30
             + self.community * 0.20),
            4,
        )
        raw = f"{self.repo_name}:{self.evaluation_timestamp}"
        self.id = hashlib.sha256(raw.encode()).hexdigest()[:12]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "repo_name": self.repo_name,
            "repo_url": self.repo_url,
            "description": self.description,
            "domain": self.domain,
            "code_quality": self.code_quality,
            "maintenance": self.maintenance,
            "relevance": self.relevance,
            "community": self.community,
            "overall_score": self.overall_score,
            "stars": self.stars,
            "forks": self.forks,
            "open_issues": self.open_issues,
            "last_updated": self.last_updated,
            "language": self.language,
            "topics": self.topics,
            "evaluation_timestamp": self.evaluation_timestamp,
        }


class GitHubToolDiscovery:
    """Discovers and evaluates GitHub repositories for each domain.

    Uses the GitHub API (when GITHUB_TOKEN is set) or falls back to
    simulated discovery for demonstration and testing.
    """

    GITHUB_API_BASE = "https://api.github.com"
    SEARCH_URL = f"{GITHUB_API_BASE}/search/repositories"

    def __init__(self, token: Optional[str] = None, min_stars: int = 10):
        self.token = token or os.environ.get("GITHUB_TOKEN")
        self.min_stars = min_stars
        self._evaluations: Dict[str, List[RepoEvaluation]] = {}
        self._github_session: Optional[Any] = None

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def discover_for_domain(self, domain: str, keywords: List[str], max_results: int = 10) -> List[RepoEvaluation]:
        """Discover and evaluate repos for a given domain."""
        logger.info(f"Discovering GitHub repos for domain '{domain}'...")

        if self.token:
            results = self._search_github_api(keywords, max_results)
        else:
            results = self._simulate_search(domain, keywords, max_results)

        evaluations = []
        for repo_data in results:
            eval_result = self._evaluate_repo(domain, repo_data)
            evaluations.append(eval_result)

        evaluations.sort(key=lambda r: r.overall_score, reverse=True)
        self._evaluations[domain] = evaluations
        return evaluations

    def discover_all_domains(
        self, domain_keywords: Dict[str, List[str]], max_per_domain: int = 5
    ) -> Dict[str, List[RepoEvaluation]]:
        """Discover and evaluate repos across multiple domains."""
        results: Dict[str, List[RepoEvaluation]] = {}
        for domain, keywords in domain_keywords.items():
            evals = self.discover_for_domain(domain, keywords, max_results=max_per_domain)
            results[domain] = evals
        return results

    def top_repos(self, domain: str, top_k: int = 3) -> List[RepoEvaluation]:
        """Return the top-k evaluated repos for a domain."""
        domain_evals = self._evaluations.get(domain, [])
        return domain_evals[:top_k]

    def top_across_all(self, top_k: int = 10) -> List[RepoEvaluation]:
        """Return the top-k repos across all domains."""
        all_evals = []
        for evals in self._evaluations.values():
            all_evals.extend(evals)
        all_evals.sort(key=lambda r: r.overall_score, reverse=True)
        return all_evals[:top_k]

    def summary(self) -> Dict[str, Any]:
        """Return a summary of all evaluations."""
        total_repos = sum(len(v) for v in self._evaluations.values())
        return {
            "domains_scanned": list(self._evaluations.keys()),
            "total_repos_evaluated": total_repos,
            "average_score": round(
                sum(e.overall_score for evals in self._evaluations.values() for e in evals) / max(total_repos, 1),
                4,
            ),
        }

    # ------------------------------------------------------------------
    # GitHub API Search
    # ------------------------------------------------------------------

    def _search_github_api(self, keywords: List[str], max_results: int) -> List[Dict[str, Any]]:
        """Search GitHub via the REST API."""
        try:
            import requests
        except ImportError:
            logger.warning("requests not installed; falling back to simulated search.")
            return self._simulate_search("api-fallback", keywords, max_results)

        query = "+".join(f'"{kw}"' for kw in keywords[:3])
        url = f"{self.SEARCH_URL}?q={query}&sort=stars&order=desc&per_page={min(max_results, 100)}"

        headers = {"Accept": "application/vnd.github.v3+json"}
        if self.token:
            headers["Authorization"] = f"token {self.token}"

        try:
            resp = requests.get(url, headers=headers, timeout=15)
            resp.raise_for_status()
            data = resp.json()
            items = data.get("items", [])
            results = []
            for item in items[:max_results]:
                results.append({
                    "name": item.get("full_name", ""),
                    "url": item.get("html_url", ""),
                    "description": item.get("description", "") or "",
                    "stars": item.get("stargazers_count", 0),
                    "forks": item.get("forks_count", 0),
                    "open_issues": item.get("open_issues_count", 0),
                    "language": item.get("language"),
                    "topics": item.get("topics", []),
                    "updated_at": item.get("updated_at", ""),
                })
            return results
        except Exception as e:
            logger.error(f"GitHub API search failed: {e}")
            return self._simulate_search("api-fallback", keywords, max_results)

    # ------------------------------------------------------------------
    # Simulated Discovery (Fallback / Testing)
    # ------------------------------------------------------------------

    def _simulate_search(self, domain: str, keywords: List[str], max_results: int) -> List[Dict[str, Any]]:
        """Generate simulated repository data when API is unavailable."""
        import random
        random.seed(hash(f"{domain}:{','.join(keywords)}") % (2**31))

        results = []
        for i in range(max_results):
            kw = keywords[i % len(keywords)].replace(" ", "-")
            name = f"awesome-{domain}-{kw}-{i+1}"
            results.append({
                "name": f"github-user/{name}",
                "url": f"https://github.com/github-user/{name}",
                "description": f"A {kw} toolkit for {domain} research and development.",
                "stars": random.randint(self.min_stars, 5000),
                "forks": random.randint(0, 500),
                "open_issues": random.randint(0, 50),
                "language": random.choice(["Python", "Jupyter Notebook", "C++", "JavaScript", "Rust"]),
                "topics": [kw, domain] + random.sample(["deep-learning", "data-science", "research", "toolkit", "api"], k=3),
                "updated_at": (_utcnow() - datetime.timedelta(days=random.randint(0, 180))).isoformat(),
            })
        return results

    # ------------------------------------------------------------------
    # 4-Dimensional Evaluation
    # ------------------------------------------------------------------

    def _evaluate_repo(self, domain: str, repo_data: Dict[str, Any]) -> RepoEvaluation:
        """Evaluate a repository across 4 dimensions."""
        import random

        stars = repo_data.get("stars", 0)
        forks = repo_data.get("forks", 0)
        open_issues = repo_data.get("open_issues", 0)
        has_description = bool(repo_data.get("description"))
        has_topics = bool(repo_data.get("topics"))
        language = repo_data.get("language")
        topics = repo_data.get("topics", [])
        updated_at = repo_data.get("updated_at")

        # Code quality: heuristic based on stars, language diversity, description
        code_quality = min(1.0, (
            0.3 * (1.0 if has_description else 0.0)
            + 0.2 * (1.0 if language else 0.0)
            + 0.3 * min(1.0, stars / 2000)
            + 0.2 * random.uniform(0.5, 1.0)
        ))

        # Maintenance: recency of updates, issue resolution
        if updated_at:
            try:
                updated = datetime.datetime.fromisoformat(updated_at.replace("Z", "+00:00"))
                days_since_update = (_utcnow().replace(tzinfo=None) - updated.replace(tzinfo=None)).days
                maintenance = max(0.0, 1.0 - days_since_update / 365.0)
            except ValueError:
                maintenance = random.uniform(0.4, 0.8)
        else:
            maintenance = random.uniform(0.4, 0.8)

        # Boost if issues are low relative to stars
        if stars > 0 and open_issues < stars * 0.01:
            maintenance = min(1.0, maintenance + 0.1)

        # Relevance: keyword matching with domain
        domain_keywords = [domain.lower()]
        relevance = 0.5  # baseline
        if has_topics:
            match_count = sum(1 for t in topics if t.lower() in domain or domain.lower() in t.lower())
            relevance = min(1.0, 0.5 + 0.1 * match_count)

        # Community: stars, forks, and issue engagement
        community = min(1.0, (
            0.4 * min(1.0, stars / 5000)
            + 0.3 * min(1.0, forks / 1000)
            + 0.3 * random.uniform(0.3, 0.9)
        ))

        return RepoEvaluation(
            repo_name=repo_data.get("name", "unknown"),
            repo_url=repo_data.get("url", ""),
            description=repo_data.get("description", ""),
            domain=domain,
            code_quality=round(code_quality, 4),
            maintenance=round(maintenance, 4),
            relevance=round(relevance, 4),
            community=round(community, 4),
            stars=stars,
            forks=forks,
            open_issues=open_issues,
            last_updated=updated_at,
            language=language,
            topics=topics,
        )
