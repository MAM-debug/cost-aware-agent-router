# Cost-Aware Agent Router

**An Adaptive Model-Routing System for Multi-Step AI Agents**

[![Python](https://img.shields.io/badge/Python-3.14.7-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.165.0-009688.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.67.0-FF4B4B.svg)](https://streamlit.io/)
[![Docker](https://img.shields.io/badge/Docker-29.8.2-2496ED.svg)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Overview

Cost-Aware Agent Router is a research-oriented engineering project focused on developing an adaptive model-routing system for multi-step AI agents.

Traditional AI agent workflows may use powerful and expensive language models for every task, even when simpler operations could be handled by smaller and less expensive models.

This project explores an alternative approach: intelligently selecting an appropriate model for each individual step based on task requirements, uncertainty, execution history, and validation results.

The objective is to investigate whether adaptive routing can reduce inference costs while maintaining task quality and reasonable execution time.

## Problem Statement

Multi-step AI agents often perform several operations with different levels of complexity.

Using the strongest available model for every operation can increase:

- Inference expenditure
- Token consumption
- Execution latency
- Unnecessary computational overhead

The project investigates how intelligent model selection can improve this trade-off.

## Project Objectives

- Develop a multi-step, tool-using AI agent.
- Implement adaptive model routing.
- Support multiple model providers.
- Introduce output validation and fallback mechanisms.
- Compare different routing strategies.
- Measure task success, inference cost, and latency.
- Conduct controlled experiments and ablation studies.
- Present experimental findings through an interactive dashboard.

## Proposed Architecture

The planned system consists of the following components:

1. **Agent Planner:** Breaks a user task into manageable steps and adapts the execution plan when necessary.
2. **Router:** Selects an appropriate model tier for each individual step.
3. **Model Providers:** Connects to supported AI model APIs.
4. **Execution Layer:** Executes the selected model's operation.
5. **Validation Layer:** Evaluates whether generated outputs meet task requirements.
6. **Fallback Mechanism:** Handles unsuccessful or inadequate operations through retries and model escalation.
7. **Budget Manager:** Tracks and enforces API expenditure limits.
8. **Experiment Logger:** Records routing decisions, token usage, latency, and execution outcomes.
9. **Analytics Dashboard:** Presents experimental performance and benchmark results.

*This architecture represents the planned system design and will evolve during implementation.*

## Routing Strategies

The project plans to compare three primary approaches:

| Strategy | Description |
|---|---|
| Always-Strong | Uses the strongest model for every step. |
| Query-Level Routing | Selects one model for the entire task. |
| Step-Level Routing | Selects models independently for individual steps. |

An all-small-model baseline may also be included for additional comparison.

## Research Questions

**RQ1:** Can step-level adaptive routing reduce inference expenditure compared with always-strong and query-level routing?

**RQ2:** Does validation-based fallback improve task success compared with routing without fallback?

**RQ3:** How do routing decisions affect task complexity, execution latency, and output quality?

## Evaluation Metrics

The system will be evaluated using:

- Task Success Rate
- Estimated Inference Cost per Task
- Actual API Expenditure
- Execution Latency
- Token Consumption
- Model Escalation Rate
- Validation Failure Rate

All experimental results will be documented transparently. No performance improvements will be claimed without supporting experiments.

## Technology Stack

### Programming Language
- Python 3.14.7

### AI Providers
- Google GenAI SDK 3.6.1
- Groq SDK 1.7.0

### Backend
- FastAPI 0.165.0
- Uvicorn 0.54.0
- Pydantic 2.14.4
- HTTPX 0.28.1

### Data & Analytics
- NumPy 2.5.5
- SQLite (Python built-in)
- Matplotlib 3.11.2

### Frontend
- Streamlit 1.67.0

### Testing
- Pytest 9.2.0

### Development & Deployment
- Git 2.54.0
- Docker 29.8.2
- Visual Studio Code

*Versions represent the initial development environment and may change as the project evolves.*

## Project Documentation

The project maintains formal engineering documentation to guide implementation and preserve design decisions.

| Document | Version | Description |
|---|---|---|
| Software Requirements Specification (SRS) | v0.2 | Defines functional and non-functional requirements, system scope, assumptions, and acceptance criteria. |

The SRS serves as the requirements baseline for implementation.

See [`docs/engineering-review/`](docs/engineering-review/) for engineering review documentation.

## Planned Project Structure

```text
cost-aware-agent-router/
│
├── app/
│   └── providers/
│
├── experiments/
│   └── baselines/
│
├── benchmarks/
├── database/
├── analysis/
├── tests/
├── research/
├── dashboard/
├── docs/
│   └── engineering-review/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── LICENSE
└── Dockerfile
```

*The structure is an initial blueprint. Additional modules and configuration files will be introduced as needed.*

## Getting Started

### Prerequisites

- Python 3.14.7 or a compatible supported version
- Git
- API access to supported model providers
- Docker (for containerized execution)

### Installation

Clone the repository:

```bash
git clone https://github.com/MAM-debug/cost-aware-agent-router.git
cd cost-aware-agent-router
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Environment Configuration

Create a `.env` file in the project root and configure your API credentials:

```env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
```

Never commit API keys or other sensitive credentials to version control.

### Docker

Docker support is planned to provide a reproducible application environment and simplify deployment.

Container configuration will be introduced as the application architecture develops.

## Research & Development Approach

Development and research will progress together.

The workflow will include:

1. Literature review and identification of research gaps.
2. Requirements analysis and architecture design.
3. Core system implementation.
4. Baseline development.
5. Benchmark construction.
6. Controlled experimental evaluation.
7. Ablation studies.
8. Result analysis and documentation.

## Current Project Status

**Status:** Requirements & Engineering Design

Current progress:

- Git repository initialized.
- Python virtual environment configured.
- Initial dependencies installed.
- Software Requirements Specification (SRS) v0.2 prepared.
- Initial system architecture and requirements documented.
- Engineering review and implementation planning in progress.

Core application components and the routing engine are not yet implemented.

Experimental results and performance claims are not yet available.

## Developer

**Muhammad Abdullah Mateen**

BS Computer Science Student  
University of Karachi — UBIT

**Areas of Interest**
- Artificial Intelligence
- AI Agents and Agentic Workflows
- LLM Model Routing
- AI Automation
- Data Analytics

**Connect**

- GitHub: [MAM-debug](https://github.com/MAM-debug)
- LinkedIn: [Muhammad Abdullah Mateen](https://linkedin.com/in/mam-debug)

## Contributions

Contributions, suggestions, and constructive feedback are welcome.

For major changes, please open an issue first to discuss the proposed improvement.

## License

This project is licensed under the **MIT License**.

See the [LICENSE](LICENSE) file for details.

---

**Built as an independent research and engineering project.**