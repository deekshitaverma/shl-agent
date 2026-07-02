from app.catalog import load_catalog

catalog = load_catalog()


def search_catalog(query: str, limit: int = 10):
    query = query.lower()

    results = []

    for assessment in catalog:

        score = 0

        # Search in assessment name
        if query in assessment.get("name", "").lower():
            score += 5

        # Search in description
        if query in assessment.get("description", "").lower():
            score += 3

        # Search in job levels
        if query in assessment.get("job_levels_raw", "").lower():
            score += 2

        # Search in keys/categories
        if query in " ".join(assessment.get("keys", [])).lower():
            score += 2

        if score > 0:
            results.append((score, assessment))

    results.sort(reverse=True, key=lambda x: x[0])

    return [item[1] for item in results[:limit]]