# Agent Guidelines (Harness Engineering 2026)

This repository follows the *harness engineering* design standards for autonomous AI operations.

## Main Rules
1. Agents must use files and directories relevant to the assigned task.
2. Avoid *doom loops* during editing. If *LoopDetectionMiddleware* issues a warning, stop, rethink your strategy, and do not force the wrong path.
3. Always consider the "Reasoning Sandwich": leverage high reasoning for planning and verification, but use standard reasoning for regular implementations to ensure efficiency.
4. Use the provided directories:
    - `agents/`: Prompt system definitions
    - `engine/`: Core of the Agent Loop  
    - `middleware/`: Execution controls
    - `tools/`: External tool implementations

## Objective
- Ensure the agent has deep context awareness so that its decision-making is accurate and efficient.
