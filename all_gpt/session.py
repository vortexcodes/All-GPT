"""Conversation orchestration logic for the All-GPT prototype."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List

from .selector import ModelSelector, RankedModel


@dataclass
class ConversationTurn:
    """Represents a single conversational exchange."""

    sender: str
    message: str


@dataclass
class ConversationSession:
    """Track the conversation history and selected AI model."""

    selector: ModelSelector
    requested_features: List[str]
    history: List[ConversationTurn] = field(default_factory=list)
    model_cache: Dict[str, RankedModel] = field(default_factory=dict)

    def pick_model(self, features: Iterable[str] | None = None) -> RankedModel:
        """Select the most suitable model for the requested features."""

        key = ",".join(sorted(feature.lower() for feature in (features or self.requested_features)))
        if key not in self.model_cache:
            ranked = self.selector.best(features or self.requested_features)
            self.model_cache[key] = ranked
        return self.model_cache[key]

    def record_user_prompt(self, prompt: str) -> None:
        self.history.append(ConversationTurn(sender="user", message=prompt))

    def record_model_response(self, response: str, model_name: str) -> None:
        self.history.append(ConversationTurn(sender=model_name, message=response))

    def simulate_model_response(self, prompt: str, ranked_model: RankedModel) -> str:
        """Return a deterministic placeholder response for demonstration purposes."""

        features_text = ", ".join(sorted(self.requested_features)) or "general"
        response = (
            f"[{ranked_model.profile.display_name}] Based on the requested features ({features_text}), "
            f"the model suggests: {prompt}"
        )
        return response

    def submit_prompt(self, prompt: str, features: Iterable[str] | None = None) -> ConversationTurn:
        """Submit a prompt and capture the synthetic model response."""

        self.record_user_prompt(prompt)
        ranked_model = self.pick_model(features)
        response = self.simulate_model_response(prompt=prompt, ranked_model=ranked_model)
        self.record_model_response(response=response, model_name=ranked_model.profile.display_name)
        return self.history[-1]

    def conversation_summary(self) -> str:
        """Return the conversation history as a printable transcript."""

        lines = []
        for turn in self.history:
            lines.append(f"{turn.sender}: {turn.message}")
        return "\n".join(lines)
