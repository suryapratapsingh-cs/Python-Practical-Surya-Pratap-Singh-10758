# Name: Surya Pratap Singh
# Roll No: RU_25-10758
# Unit: 4
# Question No: 4.1
# Title: Multi-File Log Analyzer & Report Generator

import os
import random
import string
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

# ---------- 1. Generate sample log (write mode) ----------
random.seed(7)
messages = {
    "INFO": ["User login successful", "Page loaded successfully", "Backup completed successfully",
             "Server started on port 8080", "Cache cleared successfully"],
    "WARNING": ["Disk usage above 80 percent", "Slow response from database", "Memory usage is high"],
    "ERROR": ["Database connection failed", "File not found on server", "Payment request failed", "Server timeout error"],
}
start = datetime(2026, 12, 19, 8, 0, 0)
with open(LOG, "w") as f:
    for i in range(30):
        level = random.choices(["INFO", "WARNING", "ERROR"], weights=[5, 3, 2])[0]
        stamp = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{stamp} {level} {random.choice(messages[level])}\n")

# ---------- 2. Parse log (read mode) ----------
total_lines = total_words = total_chars = 0
levels = Counter()
word_counter = Counter()

with open(LOG, "r") as f:
    for line in f:
        total_lines += 1
        total_chars += len(line)
        total_words += len(line.split())
        parts = line.strip().split(" ", 3)          # date, time, level, message
        levels[parts[2]] += 1
        for w in parts[3].lower().split():
            w = w.strip(string.punctuation)
            if w:
                word_counter[w] += 1

top5 = word_counter.most_common(5)

# ---------- 3. Write formatted report (write mode) ----------
with open(REPORT, "w") as f:
    f.write("=" * 40 + "\n")
    f.write("        SERVER LOG ANALYSIS REPORT\n")
    f.write("=" * 40 + "\n")
    f.write(f"Total lines      : {total_lines}\n")
    f.write(f"Total words      : {total_words}\n")
    f.write(f"Total characters : {total_chars}\n\n")
    f.write("Severity counts:\n")
    for lvl in ("INFO", "WARNING", "ERROR"):
        f.write(f"  {lvl:<8}: {levels[lvl]}\n")
    f.write("\nTop 5 most frequent words (in messages):\n")
    for rank, (word, count) in enumerate(top5, 1):
        f.write(f"  {rank}. {word:<12} -> {count}\n")

# ---------- 4. Append audit log (append mode) ----------
with open(AUDIT, "a") as f:
    f.write(f"Log analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

with open(REPORT) as f:
    print(f.read())
print("Files created/updated: server.log, report.txt, audit.txt")
