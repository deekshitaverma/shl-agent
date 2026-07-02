from app.search import search_catalog

results = search_catalog("java")

print(len(results))

for r in results:
    print(r["name"])