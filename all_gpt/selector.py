"""Tools for ranking candidate AI models based on requested features."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Sequence

from .models import DEFAULT_MODELS, ModelProfile


@dataclass
class RankedModel:
    """Container for a model and its heuristic suitability score."""

    profile: ModelProfile
    score: int

    def to_row(self) -> List[str]:
        return [
            self.profile.display_name,
            str(self.score),
            ", ".join(sorted(self.profile.strengths)),
            self.profile.cost_tier,
            self.profile.latency,
        ]


class ModelSelector:
    """Rank available models against user requested features."""

    def __init__(self, models: Sequence[ModelProfile] | None = None) -> None:
        self.models = list(models) if models is not None else list(DEFAULT_MODELS)

    def rank(self, requested_features: Iterable[str]) -> List[RankedModel]:
        """Return a list of models sorted by suitability."""

        features = [feature.strip().lower() for feature in requested_features if feature.strip()]
        ranking = [
            RankedModel(profile=model, score=model.score(features))
            for model in self.models
        ]
        ranking.sort(key=lambda ranked: (ranked.score, ranked.profile.context_length), reverse=True)
        return ranking

    def best(self, requested_features: Iterable[str]) -> RankedModel:
        """Return the top scoring model."""

        ranked = self.rank(requested_features)
        if not ranked:
            raise ValueError("No models available for ranking.")
        return ranked[0]
