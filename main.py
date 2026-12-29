from file_ops import write_csv, read_csv, write_json, read_json

students = [
    {"name": "Asha", "marks": 85},
    {"name": "Ravi", "marks": 78},
    {"name": "Meena", "marks": 92},
]

write_csv("students.csv", students)
rows = read_csv("students.csv")
print("Read from CSV:")
for row in rows:
    print(row)

for row in rows:
    row["marks"] = int(row["marks"])  # CSV values are read as text

write_json("students.json", rows)
data = read_json("students.json")
print("\nRead from JSON:")
for item in data:
    print(item["name"], "-", item["marks"])
