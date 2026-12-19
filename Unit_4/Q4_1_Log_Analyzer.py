# Unit: 4 | Question: 4.1
# Multi-file server log analyzer and report generator

from collections import Counter
from datetime import datetime

log_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:00 INFO User login completed",
    "2026-12-01 09:04:00 WARNING High memory usage detected",
    "2026-12-01 09:06:00 INFO Request processed successfully",
    "2026-12-01 09:08:00 ERROR Database connection failed",
    "2026-12-01 09:10:00 INFO Database connection restored",
    "2026-12-01 09:12:00 INFO User logout completed",
    "2026-12-01 09:14:00 WARNING Slow response detected",
    "2026-12-01 09:16:00 INFO Backup started",
    "2026-12-01 09:18:00 INFO Backup completed",
    "2026-12-01 09:20:00 ERROR File not found",
    "2026-12-01 09:22:00 INFO New session created",
    "2026-12-01 09:24:00 WARNING CPU usage is high",
    "2026-12-01 09:26:00 INFO Request processed",
    "2026-12-01 09:28:00 INFO Cache refreshed",
    "2026-12-01 09:30:00 ERROR Service unavailable",
    "2026-12-01 09:32:00 INFO Service restarted",
    "2026-12-01 09:34:00 WARNING Disk space low",
    "2026-12-01 09:36:00 INFO Health check passed",
    "2026-12-01 09:38:00 INFO Server running normally"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\\n".join(log_lines) + "\\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []
characters = sum(len(line) for line in lines)

for line in lines:
    parts = line.split()
    if len(parts) >= 3 and parts[2] in severity:
        severity[parts[2]] += 1
    all_words.extend(word.strip(".,:!?").lower() for word in parts)

word_counts = Counter(word for word in all_words if word)
report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 35,
    f"Total lines: {len(lines)}",
    f"Total words: {len(all_words)}",
    f"Total characters: {characters}",
    "",
    "Severity counts:"
]
for level, count in severity.items():
    report.append(f"{level}: {count}")

report.append("\\nTop 5 frequent words:")
for word, count in word_counts.most_common(5):
    report.append(f"{word}: {count}")

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\\n")

print("\\n".join(report))
print("\\nCreated: server.log, report.txt and audit.txt")
