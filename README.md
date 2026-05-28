# CompileAI

CompileAI is a compiler-inspired AI application generation framework that transforms natural language prompts into structured full-stack software architectures using Large Language Models (LLMs).

Unlike traditional AI code generators that directly generate raw code, CompileAI introduces:

* Intermediate Representations (IR)
* validation layers
* repair mechanisms
* modular generation pipelines
* architecture-aware synthesis

The system is designed as a multi-stage AI compiler pipeline for automated software engineering.

---

# Core Idea

Traditional AI code generation systems often:

* generate inconsistent architectures,
* skip validation,
* produce broken integrations,
* and lack structured planning.

CompileAI solves this by treating software generation like a compiler pipeline.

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
Validation
↓
Repair
↓
UI Generation
↓
Authentication Generation
↓
Runtime Code Generation
↓
Evaluation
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
            │ Runtime Generator  │
            │ Final System Build │
            └────────────────────┘
```

---

# Features

## AI Intent Extraction

Extracts:

* entities
* roles
* features
* workflows
* relationships

from natural language prompts.

---

## Intermediate Representation (IR)

Compiler-inspired abstraction layer between:

* natural language
* architecture planning
* generated runtime artifacts

Benefits:

* modularity
* validation
* repairability
* deterministic transformations

---

# Architecture Planner

Automatically generates:

* frontend stack
* backend stack
* database selection
* authentication strategy
* service architecture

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

* relational schemas
* database tables
* typed columns
* inferred field types

Supports:

* type inference
* primary key inference
* timestamp inference

---

# API Schema Generator

Automatically creates REST API endpoint schemas.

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

# Validation Engine

Performs compiler-style semantic validation.

Checks:

* API ↔ DB consistency
* missing entities
* invalid mappings
* incomplete schemas
* architecture mismatches

Example:

```text
System validation passed
```

---

# Repair Engine

Automatically repairs:

* missing database tables
* broken mappings
* incomplete structures
* invalid schemas

This creates a self-healing AI generation pipeline.

---

# UI Generator

Generates frontend UI schemas from extracted features.

Example generated pages:

* Login Page
* Dashboard
* Contacts Page
* Analytics Dashboard
* Subscription Panel

Frontend Concepts:

* React
* TailwindCSS

---

# Authentication Generator

Generates:

* JWT authentication architecture
* protected route structures
* role-based access systems
* authorization configurations

Supported roles:

* Admin
* User
* Premium

---

# Runtime Code Generator

The runtime generator creates generated project artifacts inside the `generated/` directory.

Generated artifacts include:

* backend templates
* frontend templates
* API route files
* database schema files

---

# Evaluation Framework

The evaluation engine measures:

* generation completeness
* architecture consistency
* validation quality
* entity coverage
* feature coverage

Example:

```text
{'score': 100, 'status': 'PASS'}
```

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
│   │   └── auth_generator.py
│   │
│   ├── runtime/
│   │   └── codegen.py
│   │
│   ├── repair/
│   │   └── repair_engine.py
│   │
│   ├── validators/
│   │   ├── consistency_validator.py
│   │   └── json_validator.py
│   │
│   ├── schemas/
│   │   ├── ir_schema.py
│   │   ├── db_schema.py
│   │   └── api_schema.py
│   │
│   ├── utils/
│   │   ├── logger.py
│   │   ├── formatter.py
│   │   └── helpers.py
│   │
│   └── main.py
│
├── evaluation/
│   └── evaluator.py
│
├── frontend/
├── generated/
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
* TailwindCSS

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

Create a `.env` file:

```env
OPENAI_API_KEY=your_openrouter_api_key
```

---

## Run Project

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

===== UI SCHEMA =====
===== AUTH CONFIG =====
===== GENERATED PROJECT =====
===== EVALUATION =====

{'score': 100, 'status': 'PASS'}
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
* AST-based repair systems
* Multi-agent orchestration
* Real SQL synthesis
* React component synthesis
* Docker/Kubernetes deployment generation
* CI/CD integration
* Autonomous software agents

---

# Author

Shivam Singh
BTech CSE (AI/ML)
