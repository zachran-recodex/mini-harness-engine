# Mini Harness Engine (2026 Edition) 🚀

This repository is a standard **Harness Engineering** *boilerplate* for running and managing generative AI / autonomous agent operations to be more stable, efficient, and possess deep context awareness.

## Key Features
*   **Agent Loop (`engine/loop.py`)**: The driving engine that handles the automatic execution of AI models, handling functions/tools (tool-calls), and conversational flow (*stream*).
*   **Loop Detection (`middleware/loop_detection.py`)**: A protective *middleware* so that the AI agent does not get stuck in ***doom loops*** (e.g., editing the same file repeatedly without results).
*   **Context Engineering (`middleware/context_injector.py`)**: A module that automatically maps the directory environment and reads operation rules before the AI starts working.
*   **Reasoning Sandwich**: Supports the strategy of switching from high reasoning (planning/verifying) to low reasoning (regular implementation) to minimize computational costs.

## Directory Structure

```text
mini-harness-engine/
├── agents/             # Dedicated directory for agent definitions and specific prompts
├── engine/             # Execution core (*Agent Loop*)
├── middleware/         # Filters, loop protection, and contextual execution controls
├── tools/              # Tool scripts (such as File I/O, Shell Terminal)
├── AGENTS.md           # [IMPORTANT] Technical guidelines for the AI (Single Source of Truth)
└── main.py             # Entry point / main file
```

## Quick Start

1. Make sure you have Python 3.10+
2. If you plan to use these built-in tools in your project, you might need a validation library (e.g., `pip install pydantic`).
3. Run the main *engine*:

```bash
python main.py
```

## About `AGENTS.md`
This is not just standard documentation. The `AGENTS.md` file is addressed directly **to the AI agents** running within this framework. This file serves as a *Single Source of Truth* for meta-instructions so that the AI understands the architecture and limitations within the working repository.

---
*Designed using the standard Harness Engineering approach of 2026.*
