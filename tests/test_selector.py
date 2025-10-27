from all_gpt.models import DEFAULT_MODELS
from all_gpt.selector import ModelSelector


def test_selector_prefers_fast_models_for_speed_feature():
    selector = ModelSelector(DEFAULT_MODELS)
    ranking = selector.rank(["fast"])
    top_model = ranking[0]
    assert "fast" in {feature.lower() for feature in top_model.profile.strengths}


def test_selector_penalizes_weaknesses():
    selector = ModelSelector(DEFAULT_MODELS)
    ranking = selector.rank(["safety"])
    weakest = ranking[-1]
    assert "safety" in {feature.lower() for feature in weakest.profile.weaknesses}


def test_rank_is_deterministic_for_known_features():
    selector = ModelSelector(DEFAULT_MODELS)
    ranking_first = selector.rank(["analysis", "multimodal"])
    ranking_second = selector.rank(["analysis", "multimodal"])
    assert [model.profile.display_name for model in ranking_first] == [
        model.profile.display_name for model in ranking_second
    ]
