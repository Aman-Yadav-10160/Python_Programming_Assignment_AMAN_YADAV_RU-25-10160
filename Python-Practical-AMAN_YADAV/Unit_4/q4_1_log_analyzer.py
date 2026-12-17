# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

FOLDER = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(FOLDER, "server.log")
REPORT = os.path.join(FOLDER, "report.txt")
AUDIT = os.path.join(FOLDER, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Server started on port 8080",
             "Database backup completed", "User logout successful"],
    "WARNING": ["High memory usage detected", "Disk space running low",
                "Slow database response"],
    "ERROR": ["Database connection failed", "Request timeout on server",
              "User login failed"],
}


def create_log(lines=30):
    random.seed(10)
    time = datetime(2026, 12, 15, 9, 0, 0)
    with open(LOG, "w", encoding="utf-8") as file:
        for _ in range(lines):
            time += timedelta(seconds=random.randint(20, 600))
            level = random.choices(list(MESSAGES), weights=[5, 3, 2])[0]
            file.write(f"{time:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyze_log():
    lines = words = characters = 0
    levels = Counter()
    frequency = Counter()
    with open(LOG, "r", encoding="utf-8") as file:
        for line in file:
            lines += 1
            words += len(line.split())
            characters += len(line)
            _, _, level, message = line.strip().split(" ", 3)
            levels[level] += 1
            # word frequency uses the message only, not dates or levels
            frequency.update(re.findall(r"[a-z]+", message.lower()))
    return lines, words, characters, levels, frequency.most_common(5)


def write_report(lines, words, characters, levels, top_words):
    with open(REPORT, "w", encoding="utf-8") as file:
        file.write("SERVER LOG REPORT\n=================\n")
        file.write(f"Lines: {lines}\nWords: {words}\nCharacters: {characters}\n\n")
        file.write("Severity counts:\n")
        for level in MESSAGES:
            file.write(f"  {level}: {levels[level]}\n")
        file.write("\nTop 5 words:\n")
        for word, count in top_words:
            file.write(f"  {word}: {count}\n")


create_log()
write_report(*analyze_log())
with open(AUDIT, "a", encoding="utf-8") as file:
    file.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

with open(REPORT, "r", encoding="utf-8") as file:
    print(file.read())
