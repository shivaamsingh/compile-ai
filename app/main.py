from app.pipeline.intent_extractor import extract_intent
from app.pipeline.planner import create_architecture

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