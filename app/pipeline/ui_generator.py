def generate_ui_schema(ir):

    pages = []

    for feature in ir.features:

        page={
            "page_name": feature,
            "framework": "React"
        }
        pages.append(page)

    return {
        "frontend": "React",
        "styling": "TailwindCSS",
        "pages": pages
    }