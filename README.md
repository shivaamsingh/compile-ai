# CompileAI

CompileAI is a compiler-inspired AI application generation framework that transforms natural language prompts into structured full-stack application architectures using Large Language Models (LLMs).

Unlike traditional AI code generators that directly produce raw code, CompileAI introduces:

* Intermediate Representations (IR),
* validation layers,
* repair mechanisms,
* modular generation pipelines,
* and architecture-aware synthesis.

The project is designed as a multi-stage AI compiler pipeline for automated software engineering.

---

# Core Idea

Traditional AI code generation systems often:

* generate inconsistent architectures,
* skip validation,
* produce broken integrations,
* and lack structured planning.

CompileAI solves this by treating application generation like a compiler pipeline.

Instead of:

```text
Prompt → Code
```

CompileAI performs:

```text
Prompt
↓
Intent Extraction
↓
Intermediate Representation (IR)
↓
Architecture Planning
↓
DB Schema Generation
↓
API Schema Generation
↓
Auth Generation
↓
UI Generation
↓
Code Generation
↓
Validation
↓
Repair
↓
Generated System
```

---

# System Architecture

```text
                    ┌────────────────────┐
                    │   User Prompt      │
                    └─────────┬──────────┘
                              │
                              ▼
                 ┌────────────────────────┐
                 │ Intent Extractor       │
                 │ (LLM + IR Builder)     │
                 └─────────┬──────────────┘
                           │
                           ▼
              ┌────────────────────────────┐
              │ Intermediate Representation │
              │ (Structured IR Schema)      │
              └─────────┬──────────────────┘
                        │
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ DB Generator │ │ API Generator│ │ UI Generator │
└──────┬───────┘ └──────┬───────┘ └──────┬───────┘
       │                │                │
       └──────────┬─────┴─────────┬──────┘
                  ▼               ▼
          ┌────────────────────────────┐
          │ Validation Engine          │
          │ Cross-Layer Consistency    │
          └────────────┬───────────────┘
                       ▼
             ┌──────────────────┐
             │ Repair Engine    │
             │ Auto Corrections │
             └────────┬─────────┘
                      ▼
            ┌────────────────────┐
            │ Code Generator     │
            │ Final System Build │
            └────────────────────┘
```

---

# Features

## AI Intent Extraction

Extracts:

* entities,
* application features,
* roles,
* workflows,
* and relationships

from natural language prompts.

---

## Intermediate Representation (IR)

Compiler-inspired abstraction layer between:

* natural language,
* architecture,
* and generated systems.

Benefits:

* modularity,
* validation,
* repairability,
* deterministic transformations.

---

## Architecture Planner

Automatically generates:

* frontend architecture,
* backend architecture,
* authentication strategy,
* database technology,
* service structure.

Example:

```json
{
  "frontend": "React",
  "backend": "FastAPI",
  "database": "PostgreSQL",
  "authentication": "JWT"
}
```

---

# Database Schema Generator

Generates:

* relational database schemas,
* entities,
* typed columns,
* table relationships.

Supports:

* type inference,
* primary key inference,
* timestamp inference.

---

# API Schema Generator

Automatically creates REST API specifications.

Generated APIs:

* GET
* POST
* PUT
* DELETE

Example:

```text
/api/user
/api/contact
/api/subscription
```

---

# Authentication Generator

Generates:

* JWT-based authentication architecture,
* login flows,
* role management,
* protected route structures.

Supported Concepts:

* Admin
* User
* Premium Roles
* Session Validation

---

# UI Generator

Generates frontend UI schemas from application features.

Example generated pages:

* Login Page
* Dashboard
* Contacts Page
* Subscription Panel
* Analytics Dashboard

Target Stack:

* React
* Tailwind CSS

---

# Code Generator

The `codegen.py` module acts as the final synthesis layer.

Responsibilities:

* generate backend templates,
* generate API stubs,
* generate frontend structures,
* export structured artifacts.

Future versions will support:

* FastAPI runtime generation,
* React component generation,
* Docker deployment generation.

---

# Validation Engine

Performs compiler-style semantic validation.

Checks:

* API ↔ DB consistency,
* missing entities,
* invalid relationships,
* schema mismatches,
* incomplete architectures.

Example:

```text
System validation passed
```

---

# Repair Engine

Automatically repairs:

* missing tables,
* broken mappings,
* incomplete structures,
* invalid schemas.

This creates a self-healing generation pipeline.

---

# Evaluation Framework

The `evaluation/` module measures:

* schema correctness,
* generation consistency,
* repair accuracy,
* architecture completeness.

Future metrics:

* hallucination rate,
* schema validity score,
* endpoint consistency score.

---

# Project Structure

```text
compile-ai/
│
├── app/
│   ├── pipeline/
│   │   ├── intent_extractor.py
│   │   ├── planner.py
│   │   ├── db_generator.py
│   │   ├── api_generator.py
│   │   ├── ui_generator.py
│   │   ├── auth_generator.py
│   │   └── codegen.py
│   │
│   ├── schemas/
│   │   ├── ir_schema.py
│   │   ├── db_schema.py
│   │   └── api_schema.py
│   │
│   ├── validators/
│   │   └── consistency_validator.py
│   │
│   ├── repair/
│   │   └── repair_engine.py
│   │
│   ├── utils/
│   │   ├── logger.py
│   │   ├── formatter.py
│   │   └── helpers.py
│   │
│   ├── generated/
│   │   ├── backend/
│   │   ├── frontend/
│   │   └── schemas/
│   │
│   └── main.py
│
├── evaluation/
│   └── evaluator.py
│
├── frontend/
│
├── screenshots/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# Tech Stack

## AI Layer

* OpenRouter API
* OpenAI SDK
* LLM-based structured extraction

## Backend

* Python
* FastAPI

## Validation

* Pydantic

## Frontend

* React
* Tailwind CSS

## Database

* PostgreSQL

---

# How To Run

## Clone Repository

```bash
git clone https://github.com/shivaamsingh/compile-ai
cd compile-ai
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

---

## Activate Environment

### Windows

```powershell
.\.venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure API Key

Create `.env`

```env
OPENAI_API_KEY=your_openrouter_api_key
```

---

## Run System

```bash
python -B -m app.main
```

---

# Example Execution

```text
===== IR OUTPUT =====
===== ARCHITECTURE =====
===== DB SCHEMA =====
===== API SCHEMA =====
===== VALIDATION =====
System validation passed

===== REPAIRS =====
No repairs needed
```

---

# Research & Engineering Contributions

* Compiler-inspired AI generation architecture
* Structured Intermediate Representation (IR)
* Validation-driven generation
* Self-repairing AI pipelines
* Modular generation stages
* Multi-layer consistency verification

---

# Future Improvements

* Graph-based IR
* Multi-agent orchestration
* Automatic SQL generation
* FastAPI runtime synthesis
* React component generation
* Docker/Kubernetes deployment generation
* CI/CD integration
* AST-based repair system
* Autonomous software agents

---

# Author

Shivam Singh
BTech CSE (AI/ML)
