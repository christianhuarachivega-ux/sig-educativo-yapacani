import re

with open('src/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find all id attributes
ids = re.findall(r'id=["\']([^"\']+)["\']', html)
print(f"Total DOM IDs found: {len(ids)}")
unique_ids = []
for i in ids:
    if i not in unique_ids:
        unique_ids.append(i)

print(f"Unique DOM IDs: {len(unique_ids)}")
for idx, d_id in enumerate(unique_ids, 1):
    print(f"{idx}: {d_id}")
