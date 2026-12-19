# Unit: 4 | Question: 4.2
# Structured data ETL: CSV to JSON, XML and HTML

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

records = [
    {"ID": 1, "Name": "Asha", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Ravi", "Branch": "IT", "Score": 76, "Status": "Pass"},
    {"ID": 3, "Name": "Neha", "Branch": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 4, "Name": "Aman", "Branch": "ECE", "Score": 54, "Status": "Pass"},
    {"ID": 5, "Name": "Sara", "Branch": "IT", "Score": 39, "Status": "Fail"},
    {"ID": 6, "Name": "Karan", "Branch": "ECE", "Score": 81, "Status": "Pass"},
    {"ID": 7, "Name": "Meera", "Branch": "CSE", "Score": 67, "Status": "Pass"},
    {"ID": 8, "Name": "Dev", "Branch": "IT", "Score": 45, "Status": "Pass"},
    {"ID": 9, "Name": "Isha", "Branch": "ECE", "Score": 95, "Status": "Pass"},
    {"ID": 10, "Name": "Arjun", "Branch": "CSE", "Score": 32, "Status": "Fail"}
]

csv_file = "students.csv"
fields = ["ID", "Name", "Branch", "Score", "Status"]

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)

with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data = [
        {"ID": int(row["ID"]), "Name": row["Name"],
         "Branch": row["Branch"], "Score": float(row["Score"]),
         "Status": row["Status"]}
        for row in reader
    ]

threshold = 50
filtered = [row for row in data if row["Score"] >= threshold]

scores = [row["Score"] for row in data]
groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("Overall summary")
print("Count:", len(scores))
print("Mean:", round(statistics.mean(scores), 2))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("\\nBranch-wise summary:")
for branch, values in groups.items():
    print(branch, "count =", len(values),
          "mean =", round(statistics.mean(values), 2),
          "min =", min(values), "max =", max(values))

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(filtered, file, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = ""
for row in filtered:
    html_rows += "<tr>" + "".join(
        f"<td>{escape(str(row[key]))}</td>" for key in fields
    ) + "</tr>\\n"

html_content = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body {{font-family: Arial; margin: 30px;}}
table {{border-collapse: collapse; width: 100%;}}
th, td {{border: 1px solid #999; padding: 9px; text-align: left;}}
th {{background: #e8eef7;}}
tr:nth-child(even) {{background: #f5f5f5;}}
</style></head><body>
<h1>Student Performance Report</h1>
<p>Threshold: Score at least {threshold}</p>
<table><tr>{''.join(f'<th>{key}</th>' for key in fields)}</tr>
{html_rows}</table></body></html>"""

with open("students.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print("\\nExported filtered records to students.json, students.xml and students.html")
