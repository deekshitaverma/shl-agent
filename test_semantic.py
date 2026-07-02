from app.semantic_search import semantic_search

results = semantic_search(
    "Hiring a backend engineer with stakeholder communication skills"
)

print(f"Found {len(results)} results\n")

for assessment in results:
    print(assessment["name"])