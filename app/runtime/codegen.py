import os

def generate_project(ir, db_schema, api_schema):


    os.makedirs("generated/backend", exist_ok=True)
    os.makedirs("generated/frontend", exist_ok=True)
    os.makedirs("generated/database", exist_ok=True)

# Backend files
    with open("generated/backend/main.py", "w") as f:
        f.write("# Generated FastAPI Application")

    with open("generated/backend/routes.py", "w") as f:
        f.write("# Generated API Routes")

    with open("generated/backend/models.py", "w") as f:
        f.write("# Generated Database Models")

# Frontend files
    with open("generated/frontend/App.jsx", "w") as f:
        f.write("// Generated React App")

    with open("generated/frontend/Dashboard.jsx", "w") as f:
        f.write("// Generated Dashboard Page")

# Database schema
    with open("generated/database/schema.sql", "w") as f:
        f.write("-- Generated PostgreSQL Schema")

    generated_files = [
    "generated/backend/main.py",
    "generated/backend/routes.py",
    "generated/backend/models.py",
    "generated/frontend/App.jsx",
    "generated/frontend/Dashboard.jsx",
    "generated/database/schema.sql"
]

    return {
    "status": "generated",
    "files": generated_files
}

