def generate_auth_config(ir):


    auth_config = {
    "authentication": "JWT",
    "roles": ir.roles,
    "protected_routes": []
}

    for entity in ir.entities:

     auth_config["protected_routes"].append(
        f"/api/{entity.name.lower()}"
    )

    return auth_config

