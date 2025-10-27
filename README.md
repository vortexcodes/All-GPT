# All-GPT

A lightweight prototype that demonstrates how you can route prompts to different AI models
based on the capabilities you care about. The tool ranks the available models, sends the
prompt to the top choice, and keeps a conversation transcript so that you can iterate or
experiment with other models.

## Features

- Curated catalogue of popular AI models (OpenAI, Anthropic, Google, Perplexity, xAI, Meta).
- Heuristic scoring engine for matching model strengths with user-selected features.
- Simple command line experience that lets you send prompts and switch features on the fly.
- Conversation log so you can review the dialogue and experiment with different models.

## Getting started

1. Create a virtual environment and install the project in editable mode:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -e .
   ```

   The installation step is optional—the CLI can also be executed with `python -m all_gpt.main`.

2. Run the selector and enter prompts interactively:

   ```bash
   python -m all_gpt.main --features fast,web
   ```

   You can type `switch` to enter a new set of features or `exit` to close the session.

3. Alternatively, pass a prompt to skip the interactive loop:

   ```bash
   python -m all_gpt.main --features coding,analysis --prompt "Refactor this function"
   ```

## Running tests

```bash
pytest
```
