def validate_system(ir, db_schema, api_schema):

    errors = []

    table_names = []

    # Collect DB table names
    for table in db_schema["tables"]:
        table_names.append(table["table_name"].lower())

    # Validate API endpoints
    for endpoint in api_schema["endpoints"]:

        path = endpoint["path"]

        parts = path.split("/")

        if len(parts) > 2:

            entity_name = parts[2]

            # Remove {id}
            entity_name = entity_name.replace("{id}", "")
            entity_name = entity_name.replace("/", "")

            if entity_name not in table_names:

                errors.append(
                    f"Missing DB table for API entity: {entity_name}"
                )

    # Validate entities
    for entity in ir.entities:

        if len(entity.fields) == 0:

            errors.append(
                f"Entity '{entity.name}' has no fields"
            )

    return errors