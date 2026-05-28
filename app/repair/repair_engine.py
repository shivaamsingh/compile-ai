def repair_system(ir, db_schema, api_schema):

    repairs = []

    table_names = []

    for table in db_schema["tables"]:
        table_names.append(table["table_name"].lower())

    for endpoint in api_schema["endpoints"]:

        path = endpoint["path"]

        parts = path.split("/")

        if len(parts) > 2:

            entity_name = parts[2]

            entity_name = entity_name.replace("{id}", "")
            entity_name = entity_name.replace("/", "")

            if entity_name not in table_names:

                # Auto repair missing table
                repaired_table = {
                    "table_name": entity_name.capitalize(),
                    "columns": [
                        {
                            "name": "id",
                            "type": "INTEGER"
                        }
                    ]
                }

                db_schema["tables"].append(repaired_table)

                repairs.append(
                    f"Created missing table: {entity_name}"
                )

    return repairs