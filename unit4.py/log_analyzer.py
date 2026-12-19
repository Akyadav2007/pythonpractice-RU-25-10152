# Name: Your Name | Roll No: 001 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
from collections import Counter
from datetime import datetime
import re

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

SAMPLE_LINES = [
    "2026-01-05 08:00:01 INFO Server started successfully on port 8080",
    "2026-01-05 08:00:05 INFO User admin logged in",
    "2026-01-05 08:01:12 WARNING Disk usage above 70 percent",
    "2026-01-05 08:02:40 ERROR Database connection timeout",
    "2026-01-05 08:03:00 INFO Request received from client 10.0.0.4",
    "2026-01-05 08:03:45 INFO Request processed successfully",
    "2026-01-05 08:04:10 WARNING Memory usage above 80 percent",
    "2026-01-05 08:05:22 ERROR Failed to write cache file",
    "2026-01-05 08:06:01 INFO User guest logged in",
    "2026-01-05 08:07:18 INFO Backup started",
    "2026-01-05 08:08:33 INFO Backup completed successfully",
    "2026-01-05 08:09:50 ERROR Null pointer exception in module auth",
    "2026-01-05 08:10:05 WARNING Slow response time detected",
    "2026-01-05 08:11:27 INFO Cache cleared by admin",
    "2026-01-05 08:12:44 INFO Request received from client 10.0.0.9",
    "2026-01-05 08:13:08 ERROR Timeout while calling payment service",
    "2026-01-05 08:14:55 INFO Request processed successfully",
    "2026-01-05 08:15:30 WARNING Retry attempt for payment service",
    "2026-01-05 08:16:02 INFO Session expired for user guest",
    "2026-01-05 08:17:19 INFO Scheduled report generated",
    "2026-01-05 08:18:40 ERROR Unable to connect to backup server",
    "2026-01-05 08:19:11 INFO Server health check passed",
]


def create_sample_log():
    """Write mode ('w') creates the sample log file."""
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(SAMPLE_LINES) + "\n")
    print(f"Created {LOG_FILE} with {len(SAMPLE_LINES)} lines.")


def analyze_log():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    stop_words = {"a", "an", "the", "on", "in", "to", "of", "for", "by", "at", "and"}

    with open(LOG_FILE, "r", encoding="utf-8") as f:       # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line.rstrip("\n"))
            parts = line.split()
            total_words += len(parts)
            if len(parts) >= 3:
                levels[parts[2]] += 1
            for w in re.findall(r"[A-Za-z]+", " ".join(parts[3:]).lower()):
                if w not in stop_words:
                    words[w] += 1

    return total_lines, total_words, total_chars, levels, words.most_common(5)


def write_report(stats):
    lines, words, chars, levels, top5 = stats
    with open(REPORT_FILE, "w", encoding="utf-8") as f:    # write mode
        f.write("SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity breakdown:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {level:<8}: {levels.get(level, 0)}\n")
        f.write("\nTop 5 frequent words:\n")
        for word, count in top5:
            f.write(f"  {word:<12}: {count}\n")
    print(f"Report written to {REPORT_FILE}")


def append_audit():
    with open(AUDIT_FILE, "a", encoding="utf-8") as f:     # append mode
        f.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    print(f"Audit entry appended to {AUDIT_FILE}")


if __name__ == "__main__":
    create_sample_log()
    stats = analyze_log()
    write_report(stats)
    append_audit()
    