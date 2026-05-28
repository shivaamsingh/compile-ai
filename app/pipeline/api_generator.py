def generate_api_schema(ir):

    endpoints = []

    for entity in ir.entities:

        entity_name = entity.name.lower()

        # GET endpoint
        endpoints.append({
            "path": f"/api/{entity_name}",
            "method": "GET",
            "description": f"Get all {entity.name}"
        })

        # POST endpoint
        endpoints.append({
            "path": f"/api/{entity_name}",
            "method": "POST",
            "description": f"Create {entity.name}"
        })

        # PUT endpoint
        endpoints.append({
            "path": f"/api/{entity_name}/{{id}}",
            "method": "PUT",
            "description": f"Update {entity.name}"
        })

        # DELETE endpoint
        endpoints.append({
            "path": f"/api/{entity_name}/{{id}}",
            "method": "DELETE",
            "description": f"Delete {entity.name}"
        })

    return {
        "framework": "FastAPI",
        "endpoints": endpoints
    }