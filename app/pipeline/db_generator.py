def generate_db_schema(ir):

    tables = []

    for entity in ir.entities:

        table = {
            "table_name": entity.name,
            "columns": []
        }

        for field in entity.fields:

            column = {
                "name": field,
                "type": "TEXT"
            }

            # Simple type inference
            if "id" in field:
                column["type"] = "INTEGER"

            elif "email" in field:
                column["type"] = "VARCHAR"

            elif "created_at" in field:
                column["type"] = "TIMESTAMP"

            table["columns"].append(column)

        tables.append(table)

    return {
        "database": "PostgreSQL",
        "tables": tables
    }