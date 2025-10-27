"""Definitions for available AI model profiles."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Set


@dataclass(frozen=True)
class ModelProfile:
    """Metadata describing an available AI model and its capabilities."""

    name: str
    provider: str
    strengths: Set[str] = field(default_factory=set)
    weaknesses: Set[str] = field(default_factory=set)
    cost_tier: str = "premium"
    latency: str = "medium"
    context_length: int = 16_000

    @property
    def display_name(self) -> str:
        return f"{self.provider} {self.name}" if self.provider else self.name

    def score(self, requested_features: Iterable[str]) -> int:
        """Return a heuristic score for how well the model matches the features."""

        score = 0
        strengths_lower = {feature.lower() for feature in self.strengths}
        weaknesses_lower = {feature.lower() for feature in self.weaknesses}

        for feature in requested_features:
            feature_lower = feature.lower()
            if feature_lower in strengths_lower:
                score += 2
            elif feature_lower not in weaknesses_lower:
                score += 1
            else:
                score -= 2
        return score


DEFAULT_MODELS: List[ModelProfile] = [
    ModelProfile(
        name="GPT-4.1",
        provider="OpenAI",
        strengths={"creative", "multimodal", "analysis", "tool_use"},
        weaknesses={"costly"},
        cost_tier="premium",
        latency="medium",
        context_length=128_000,
    ),
    ModelProfile(
        name="GPT-4o mini",
        provider="OpenAI",
        strengths={"fast", "low_cost", "coding", "analysis"},
        weaknesses={"multimodal"},
        cost_tier="standard",
        latency="low",
        context_length=64_000,
    ),
    ModelProfile(
        name="Claude 3.5 Sonnet",
        provider="Anthropic",
        strengths={"reasoning", "analysis", "tool_use", "safe"},
        weaknesses={"costly"},
        cost_tier="premium",
        latency="medium",
        context_length=200_000,
    ),
    ModelProfile(
        name="Llama 3 70B",
        provider="Meta",
        strengths={"open_source", "coding", "fine_tuning", "local"},
        weaknesses={"safety"},
        cost_tier="budget",
        latency="medium",
        context_length=32_000,
    ),
    ModelProfile(
        name="Grok-1.5",
        provider="xAI",
        strengths={"fast", "creative", "trending", "open_source"},
        weaknesses={"safety"},
        cost_tier="standard",
        latency="low",
        context_length=32_000,
    ),
    ModelProfile(
        name="Gemini 1.5 Pro",
        provider="Google",
        strengths={"multimodal", "web", "analysis", "safe"},
        weaknesses={"costly"},
        cost_tier="premium",
        latency="medium",
        context_length=200_000,
    ),
    ModelProfile(
        name="Perplexity Sonar",
        provider="Perplexity",
        strengths={"web", "search", "fast", "concise"},
        weaknesses={"creative"},
        cost_tier="standard",
        latency="low",
        context_length=32_000,
    ),
]


def build_index(models: Iterable[ModelProfile]) -> Dict[str, ModelProfile]:
    """Return a case-insensitive lookup table of models by name."""

    return {model.display_name.lower(): model for model in models}
