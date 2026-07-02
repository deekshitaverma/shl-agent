from app.catalog import load_catalog

catalog = load_catalog()

print(f"Total assessments: {len(catalog)}")

print(catalog[0])