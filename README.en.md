# SAIA-HERMES — Intelligent Learning Assistance System on Hermes Agent

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Hermes Agent](https://img.shields.io/badge/Hermes%20Agent-v0.19.0%2B-purple)](https://github.com/NousResearch/hermes-agent)
[![Skills](https://img.shields.io/badge/Skills-41%20disciplines-green)](#5-repository-structure)
[![Language: ES/EN](https://img.shields.io/badge/Docs-ES%20%7C%20EN-orange)](./README.md)

**Language:** [Español](./README.md) | **English**

**SAIA-HERMES** is an open, Markdown-first framework that configures **Hermes Agent** as a **multidisciplinary university co-instructor** capable of teaching from first principles, diagnosing prior knowledge, running Socratic tutoring, drilling with adaptive difficulty, grading with analytic rubrics, and maintaining longitudinal competency tracking (`0–4`).

> **Core Principle:** SAIA-HERMES **complements** human professors and institutional LMS platforms. It **does not** replace human faculty, **does not** issue official grades, and **does not** complete exams or write theses for students ([CORE/DOCENT_POLICY.md](./CORE/DOCENT_POLICY.md)).

### Quick Start (4 Commands)

```bash
git clone https://github.com/diegomurillo2020/docente-ia-hermes.git && cd docente-ia-hermes
bash scripts/setup_hermes_profile.sh
saia-hermes model   # Choose your provider/model (>= 64K context)
saia-hermes chat    # Start an interactive tutoring session
```

> **Prefer a modern web chat app with a 1-click launcher?** See [DOCS/WEB_APP.md](./DOCS/WEB_APP.md):
> ```bash
> bash scripts/install_desktop_launcher.sh && saia-hermes-web
> ```

---

## Table of Contents

1. [What This Project Includes](#1-what-this-project-includes)
2. [Prerequisites](#2-prerequisites)
3. [Step-by-Step Installation from Scratch](#3-step-by-step-installation-from-scratch)
4. [Complete User Manual](#4-complete-user-manual)
5. [Repository Structure](#5-repository-structure)
6. [6-Layer Architecture](#6-6-layer-architecture)
7. [Extending to New Subjects and Degrees](#7-extending-to-new-subjects-and-degrees)
8. [Testing, Maintenance, and Contributing](#8-testing-maintenance-and-contributing)
9. [Origin, Academic References, and License](#9-origin-academic-references-and-license)

---

## 1. What This Project Includes

- **5 Dynamic Teaching Modes** ([CORE/TEACHING_MODES.md](./CORE/TEACHING_MODES.md)): *Explanatory Instructor*, *Socratic Tutor*, *Practice Coach*, *Academic Evaluator*, and *Academic Mentor*.
- **9 Operational Pedagogical Methodologies** ([METHODOLOGIES/](./METHODOLOGIES/SOCRATIC_METHOD.md)): Socratic Method, Direct Instruction, Scaffolding (`S1–S4`), Evidence-Based Adaptive Learning (no rigid learning-styles myths), Active Recall, Spaced Repetition, Project-Based Learning, Metacognition, and Analytic Rubrics.
- **41 Disciplinary Specializations (`SKILL.md`)** ([skills/](./skills/mathematics/SKILL.md)) compatible with `agentskills.io` and `Hermes v0.19.0` across 6 domains:
  - **Mathematics:** `arithmetic`, `algebra`, `calculus`, `linear-algebra`, `probability-statistics`.
  - **Physics:** `mechanics`, `thermodynamics`, `electromagnetism`, `waves`.
  - **Chemistry:** `general-chemistry`, `inorganic-chemistry`, `organic-chemistry`.
  - **Computing & Tech:** `programming-fundamentals`, `cpp`, `python`, `algorithms`, `databases`, `software-engineering`, `artificial-intelligence`, `data-science`, `big-data`, `networks-os`.
  - **Engineering:** `systems-engineering`, `informatics-engineering`, `electronics`, `electrical-engineering`, `industrial-engineering`, `mechanical-engineering`, `civil-engineering`.
  - **Scientific Research:** `research-methodology`, `academic-writing`, `scientific-statistics`, `experimental-design`, `literature-review`, `thesis-projects`.
- **12 Deep Pillar Topics in [`KNOWLEDGE/`](./KNOWLEDGE/INDEX.md)** featuring computationally verified worked examples, graded exercises, and common misconceptions (`E1`–`E5`).
- **Scalable Dual Memory (`0–4`)** ([STUDENT_STATE/](./STUDENT_STATE/STUDENT_PROFILE.md)) aligned with Hermes native limits (`USER.md ≤ 1375` chars, `MEMORY.md ≤ 2200` chars).
- **Assessment Engine & Test Suite** ([ASSESSMENT/README.md](./ASSESSMENT/README.md) and [TESTS/TEST_CASES.md](./TESTS/TEST_CASES.md)).

> *Note:* Internal framework documents, skills, and knowledge modules are written in **Spanish**, while SAIA-HERMES can interact with students in Spanish or English depending on the prompt.

---

## 2. Prerequisites

1. **Operating System:** Linux, macOS, or Windows via WSL2.
2. **Hermes Agent (`v0.19.0` or newer):** Install from [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent):
   ```bash
   curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
   hermes --version
   ```
3. **LLM Provider with `≥ 64,000` Token Context (`64K`):**
   - `Hermes Agent v0.19.0` rejects models below `64K` context at startup.
   - **Recommended (Cloud):** Anthropic (**Claude**), OpenAI (**GPT**), xAI (**Grok**), Alibaba (**Qwen Cloud**), **DeepSeek**, Moonshot (**Kimi**), Google (**Gemini**), or **OpenRouter**.
   - **Optional Offline (Local Ollama):** Requires `≥ 64K`–`128K` native context with `tools` support (e.g., `llama3.1:8b` or `ministral-3:8b`). *Note: `32K` models like `qwen2.5:7b` are rejected by Hermes, and `8B` local models on low-VRAM hardware (`≤ 4 GB`) exhibit high latency and lower mathematical rigor than Cloud models.*
4. **Recommended Verification Tools (`execute_code` / `terminal`):** `python3` (built in), and optionally `g++` (for C++ labs) plus `numpy` / `sympy` / `scipy`.

---

## 3. Step-by-Step Installation from Scratch

### Step 1 — Clone the Repository
```bash
git clone https://github.com/diegomurillo2020/docente-ia-hermes.git
cd docente-ia-hermes
```

### Step 2 — Create and Link the Isolated Hermes Profile
[scripts/setup_hermes_profile.sh](./scripts/setup_hermes_profile.sh) creates an isolated profile named `saia-hermes` under `~/.hermes/profiles/saia-hermes` (leaving your default Hermes profile untouched), symlinks `SOUL.md`, seeds `memories/USER.md` and `MEMORY.md`, and registers `skills/` in `skills.external_dirs`:

```bash
bash scripts/setup_hermes_profile.sh
```

> **Important:** Do not create `.hermes.md` or `HERMES.md` at the repository root; in `Hermes v0.19.0` they override `AGENTS.md`.

### Step 3 — Configure Your LLM Provider and Model
- **Option A — Interactive wizard (API key or OAuth):**
  ```bash
  saia-hermes model
  ```
- **Option B — Multi-provider `.env` file:** Edit `~/.hermes/profiles/saia-hermes/.env` (seeded from [scripts/saia-hermes.env.example](./scripts/saia-hermes.env.example)), uncomment your provider key (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `XAI_API_KEY`, `DASHSCOPE_API_KEY`, `DEEPSEEK_API_KEY`, `GEMINI_API_KEY`, `KIMI_API_KEY`, or `OPENROUTER_API_KEY`), then run `saia-hermes model`.
- **Option C — Automatic fallback:** `saia-hermes fallback add`
- **Option D — Local Ollama (`128K`):** See [DOCS/HERMES_CONFIGURATION.md](./DOCS/HERMES_CONFIGURATION.md).

### Step 4 — Verify Status & Start Learning
```bash
saia-hermes status
saia-hermes prompt-size
saia-hermes chat
```

You can also run a one-off session with any supported provider:
```bash
saia-hermes --provider anthropic -m claude-sonnet-4-6 chat
saia-hermes --provider openai-api -m gpt-4o chat
saia-hermes --provider xai -m grok-4.3 chat
saia-hermes --provider alibaba -m qwen3.7-plus chat
saia-hermes --provider deepseek -m deepseek-chat chat
```

---

## 4. Complete User Manual

| Scenario | Activated Mode | Example Prompt |
|---|---|---|
| **New topic from scratch** | **A — Explanatory Instructor** | *"I want to learn Gauss's Law from scratch. Diagnose my prerequisites first and teach step by step."* |
| **Stuck on homework or a bug** | **B — Socratic Tutor** | *"My C++ code segfaults / my integral gives X. Here is my attempt: [...]. Guide me without giving away the answer."* |
| **Exam drill** | **C — Practice Coach** | *"Drill me on limiting reagents starting at intermediate difficulty; level up only after 2 consecutive correct answers."* |
| **Graded mock exam** | **D — Academic Evaluator** | *"Give me a 4-question Linear Algebra mock exam with no hints until I submit, then grade using a rubric."* |
| **Study or thesis planning** | **E — Academic Mentor** | *"I have Calculus and Databases midterms in 10 days; check my competencies and build a spaced-repetition schedule."* |

---

## 5. Repository Structure

| Path | Purpose | Phase |
|---|---|---|
| [SOUL.md](./SOUL.md) | Pedagogical identity, values, and co-instructor role (`$HERMES_HOME/SOUL.md`) | Phase 2 |
| [AGENTS.md](./AGENTS.md) | Operational orchestrator loaded from `cwd`, per-turn flow, and tool policy | Phase 2 |
| [CORE/](./CORE/DOCENT_POLICY.md) | 7 core modules: policy, pedagogical engine, modes, diagnosis, evaluation, errors, supervision | Phase 2 |
| [STUDENT_STATE/](./STUDENT_STATE/STUDENT_PROFILE.md) | `USER.md`, `MEMORY.md` (`§`-delimited Hermes templates) + longitudinal `0–4` tracking | Phase 3 |
| [METHODOLOGIES/](./METHODOLOGIES/SOCRATIC_METHOD.md) | 9 executable pedagogical methodologies with verified DOI literature | Phase 4 |
| [skills/_TEMPLATE_SKILL.md](./skills/_TEMPLATE_SKILL.md) | 15-section universal skill template (`agentskills.io`) | Phase 5 |
| [skills/](./skills/mathematics/SKILL.md) | 41 specializations across 6 university domains | Phase 6 |
| [KNOWLEDGE/INDEX.md](./KNOWLEDGE/INDEX.md) | 10-point topic template + 12 computationally verified pillar topics | Phase 7 |
| [ASSESSMENT/README.md](./ASSESSMENT/README.md) | Diagnostic, formative/summative, anti-memorization generator (`Q1–Q4`), rubrics | Phase 8 |
| [TESTS/TEST_CASES.md](./TESTS/TEST_CASES.md) | 12 required scenarios, disciplinary/memory tests, and KPIs | Phase 9 |
| [DOCS/INSTALLATION.md](./DOCS/INSTALLATION.md) | Installation, multi-provider setup, curriculum extension, backup guides | Phase 10 |
| [DOCS/WEB_APP.md](./DOCS/WEB_APP.md) | Student web chat app (`web/`), 1-click launcher (`launch_saia_web.sh`), and desktop entry | Web App |
| [scripts/setup_hermes_profile.sh](./scripts/setup_hermes_profile.sh) | Portable profile installer + [scripts/saia-hermes.env.example](./scripts/saia-hermes.env.example) | Phase 10 |

---

## 6. 6-Layer Architecture

```text
Identity (SOUL.md in $HERMES_HOME)
   └── Orchestration (AGENTS.md in cwd)
          ├── Docent Core (CORE/*.md — on-demand reads)
          ├── Methodologies (METHODOLOGIES/*.md — on-demand reads)
          ├── Specializations (skills/**/SKILL.md — progressive disclosure via external_dirs)
          ├── Knowledge Base (KNOWLEDGE/** — targeted search_files/read_file)
          └── Memory & Assessment (memories/USER.md & MEMORY.md ↔ STUDENT_STATE/ + ASSESSMENT/)
```

---

## 7. Extending to New Subjects and Degrees

You can add any new subject without editing `SOUL.md`, `AGENTS.md`, or `CORE/`:
1. Instantiate [skills/_TEMPLATE_SKILL.md](./skills/_TEMPLATE_SKILL.md) into `skills/<area>/<subject>/SKILL.md` with a unique `name`.
2. Add verified theory, worked problems, and misconceptions in `KNOWLEDGE/<area>/<subject>/<topic>.md` using [KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md](./KNOWLEDGE/_TEMPLATE_KNOWLEDGE.md), and register it in [KNOWLEDGE/INDEX.md](./KNOWLEDGE/INDEX.md).
3. Follow the validation checklist in [DOCS/EXTENDING_CURRICULUM.md](./DOCS/EXTENDING_CURRICULUM.md).

---

## 8. Testing, Maintenance, and Contributing

- **Validation Status:** Integration with `Hermes Agent v0.19.0` (`SOUL.md`, `AGENTS.md`, `41` skills via `external_dirs`, `MemoryStore` without drift, link integrity, and computational reference checks) is verified; see honest results and local `8B` limitations in [TESTS/ACCEPTANCE_CRITERIA.md](./TESTS/ACCEPTANCE_CRITERIA.md).
- **Backup:** Run `saia-hermes backup` (details in [DOCS/MAINTENANCE_AND_BACKUP.md](./DOCS/MAINTENANCE_AND_BACKUP.md)).
- **Contributing:** New subjects, `KNOWLEDGE/` pillars, and translations are welcome! See [CONTRIBUTING.md](./CONTRIBUTING.md).

---

## 9. Origin, Academic References, and License

- **Academic Origin:** Monograph *Diseño y desarrollo de un prototipo de sistema de asistencia inteligente basado en Hermes Agent para el acompañamiento docente universitario mediante estrategias pedagógicas adaptativas y aprendizaje por competencias* (Diego Daniel Alejo Murillo, EMI, La Paz, Bolivia, 2026).
- **License:** Distributed under the [MIT License](./LICENSE) — free to use, adapt, and share with attribution.
