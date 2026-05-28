from app.pipeline.intent_extractor import extract_intent

from app.pipeline.planner import create_architecture

from app.pipeline.db_generator import generate_db_schema

from app.pipeline.api_generator import generate_api_schema

from app.validators.consistency_validator import validate_system

from app.repair.repair_engine import repair_system

from app.pipeline.auth_generator import generate_auth_config

from app.pipeline.ui_generator import generate_ui_schema
from app.runtime.codegen import generate_project
from evaluation.evaluator import evaluate_pipeline

prompt = """
Build a CRM with:
- login
- contacts
- dashboard
- admin analytics
- premium subscriptions
"""

# Stage 1: Intent Extraction
ir = extract_intent(prompt)

print("\n===== IR OUTPUT =====\n")
print(ir)

# Stage 2: Architecture Planning
architecture = create_architecture(ir)

print("\n===== ARCHITECTURE =====\n")
print(architecture)

# Stage 3: DB Schema Generation
db_schema = generate_db_schema(ir)

print("\n===== DB SCHEMA =====\n")
print(db_schema)

# Stage 4: API Schema Generation
api_schema = generate_api_schema(ir)

print("\n===== API SCHEMA =====\n")
print(api_schema)

# Stage 5: Validation
validation_errors = validate_system(
    ir,
    db_schema,
    api_schema
)

print("\n===== VALIDATION =====\n")

if len(validation_errors) == 0:
    print("System validation passed")

else:
    for error in validation_errors:
        print(error)
        
# Stage 6: Repair Engine
repairs = repair_system(
    ir,
    db_schema,
    api_schema
)

print("\n===== REPAIRS =====\n")

if len(repairs) == 0:
    print("No repairs needed")

else:
    for repair in repairs:
        print(repair)
        
# Stage 7: UI Generation
ui_schema = generate_ui_schema(ir)

print("\n===== UI SCHEMA =====\n")
print(ui_schema)

# Stage 8: Authentication Generation
auth_config = generate_auth_config(ir)

print("\n===== AUTH CONFIG =====\n")
print(auth_config)

# Stage 9: Code Generation
generated_project = generate_project(
    ir,
    db_schema,
    api_schema
)

print("\n===== GENERATED PROJECT =====\n")
print(generated_project)

# Stage 10: Evaluation
evaluation_result = evaluate_pipeline(
    ir,
    validation_errors
)

print("\n===== EVALUATION =====\n")
print(evaluation_result)