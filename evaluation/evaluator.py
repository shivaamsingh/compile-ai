def evaluate_pipeline(ir, validation_errors):


    score = 100

# Check entities
    if len(ir.entities) == 0:
        score -= 30

# Check features
    if len(ir.features) == 0:
        score -= 20

# Validation penalties
    if len(validation_errors) > 0:
        score -= 20

# Role penalties
    if len(ir.roles) == 0:
        score -= 10

# Final status
    status = "PASS"

    if score < 70:
        status = "FAIL"

    return {
    "score": score,
    "status": status,
    "entities": len(ir.entities),
    "features": len(ir.features),
    "validation_errors": len(validation_errors)
}

