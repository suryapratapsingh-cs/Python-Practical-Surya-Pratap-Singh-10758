# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 4
# Question No: 4.2
# Title: Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import os
import statistics
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
THRESHOLD = 60                          # keep only students scoring >= 60

# ---------- 1. Create the input CSV ----------
rows = [
    (1, "Aarav Sharma", "CSE", 85), (2, "Isha Verma", "ECE", 72),
    (3, "Rohan Singh", "CSE", 45), (4, "Priya Patel", "ME", 91),
    (5, "Karan Yadav", "ECE", 58), (6, "Sneha Gupta", "CSE", 67),
    (7, "Vikas Kumar", "ME", 39), (8, "Anjali Mishra", "ECE", 80),
    (9, "Deepak Rao", "ME", 64), (10, "Meera Nair", "CSE", 76),
    (11, "Sahil Khan", "ECE", 52), (12, "Pooja Joshi", "ME", 88),
]
with open(CSV_FILE, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    for rid, name, branch, score in rows:
        w.writerow([rid, name, branch, score, "Pass" if score >= 40 else "Fail"])

# ---------- 2. Extract: read CSV ----------
with open(CSV_FILE, newline="") as f:
    records = list(csv.DictReader(f))
for r in records:
    r["ID"] = int(r["ID"])
    r["Score"] = int(r["Score"])

# ---------- 3. Transform: statistics + filter ----------
scores = [r["Score"] for r in records]
overall = {"count": len(scores), "mean": round(statistics.mean(scores), 2),
           "min": min(scores), "max": max(scores)}

by_branch = {}
for r in records:
    by_branch.setdefault(r["Branch"], []).append(r["Score"])
group_stats = {b: {"count": len(s), "mean": round(statistics.mean(s), 2), "min": min(s), "max": max(s)}
               for b, s in by_branch.items()}

filtered = [r for r in records if r["Score"] >= THRESHOLD]

print("Overall:", overall)
for b, s in group_stats.items():
    print(f"Branch {b}: {s}")
print(f"Records with Score >= {THRESHOLD}: {len(filtered)} of {len(records)}")

# ---------- 4. Load: JSON ----------
with open(os.path.join(BASE, "students_filtered.json"), "w") as f:
    json.dump({"threshold": THRESHOLD, "overall": overall, "by_branch": group_stats,
               "records": filtered}, f, indent=4)

# ---------- 4. Load: XML ----------
root = ET.Element("students", threshold=str(THRESHOLD))
for r in filtered:
    st = ET.SubElement(root, "student", id=str(r["ID"]))
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(st, key.lower()).text = str(r[key])
summary = ET.SubElement(root, "summary")
for k, v in overall.items():
    ET.SubElement(summary, k).text = str(v)
tree = ET.ElementTree(root)
ET.indent(tree, space="  ")
tree.write(os.path.join(BASE, "students_filtered.xml"), encoding="utf-8", xml_declaration=True)

# ---------- 4. Load: HTML ----------
html_rows = "".join(
    f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
    f"<td>{r['Score']}</td><td>{r['Status']}</td></tr>\n" for r in filtered)
branch_rows = "".join(
    f"<tr><td>{b}</td><td>{s['count']}</td><td>{s['mean']}</td><td>{s['min']}</td><td>{s['max']}</td></tr>\n"
    for b, s in group_stats.items())
html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Student Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 30px; background: #f7f7f7; }}
  h2 {{ color: #1f2a44; }}
  table {{ border-collapse: collapse; width: 70%; margin-bottom: 30px; background: white; }}
  th {{ background: #1f2a44; color: white; padding: 10px; }}
  td {{ border: 1px solid #ccc; padding: 8px; text-align: center; }}
  tr:nth-child(even) {{ background: #eef1f7; }}
</style>
</head>
<body>
<h2>Students with Score &gt;= {THRESHOLD}</h2>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{html_rows}</table>
<h2>Branch-wise Summary</h2>
<table>
<tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr>
{branch_rows}</table>
</body>
</html>
"""
with open(os.path.join(BASE, "students_report.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Files created: students.csv, students_filtered.json, students_filtered.xml, students_report.html")
