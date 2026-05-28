def create_architecture(ir):

    architecture = {
        "frontend": "React",
        "backend": "FastAPI",
        "database": "PostgreSQL",
        "authentication": "JWT",
        "entities": [],
        "roles": ir.roles,
        "features": ir.features
    }

    # Add entities
    for entity in ir.entities:
        architecture["entities"].append({
            "name": entity.name,
            "fields": entity.fields
        })

    return architecture