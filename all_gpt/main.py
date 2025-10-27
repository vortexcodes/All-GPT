"""Command line interface for experimenting with the All-GPT selector."""
from __future__ import annotations

import argparse
from typing import List

from .selector import ModelSelector
from .session import ConversationSession


def parse_args(argv: List[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prototype prompt router for multiple AI providers.")
    parser.add_argument(
        "--features",
        type=lambda value: [item.strip() for item in value.split(",") if item.strip()],
        default=[],
        help="Comma separated list of required features (e.g. fast, web, coding).",
    )
    parser.add_argument(
        "--prompt",
        type=str,
        help="Optional prompt to send immediately instead of starting the interactive loop.",
    )
    return parser.parse_args(argv)


def interactive_loop(session: ConversationSession) -> None:
    print("All-GPT: multi-model prompt router prototype")
    print("Type 'exit' to finish or 'switch' to choose new features.")

    current_features = session.requested_features
    while True:
        prompt = input("Enter your prompt: ").strip()
        if prompt.lower() == "exit":
            break
        if prompt.lower() == "switch":
            features_line = input("Enter new comma-separated features: ")
            current_features = [item.strip() for item in features_line.split(",") if item.strip()]
            if current_features:
                print(f"Updated features: {', '.join(current_features)}")
            continue
        ranked = session.pick_model(current_features)
        print(f"Sending prompt to {ranked.profile.display_name} (score: {ranked.score})")
        response = session.submit_prompt(prompt, features=current_features)
        print(response.message)

    print("Conversation transcript:")
    print(session.conversation_summary())


def main(argv: List[str] | None = None) -> None:
    args = parse_args(argv)
    requested_features = args.features or []
    selector = ModelSelector()
    session = ConversationSession(selector=selector, requested_features=requested_features)

    if args.prompt:
        ranked = session.pick_model(requested_features)
        print(f"Selected {ranked.profile.display_name} with score {ranked.score}")
        response_turn = session.submit_prompt(args.prompt, features=requested_features)
        print(response_turn.message)
    else:
        interactive_loop(session)


if __name__ == "__main__":  # pragma: no cover - CLI entrypoint
    main()
