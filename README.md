Log Analysis Tools

Analyze, filter, and summarize system log files efficiently using Python. This project includes functions to filter logs by level, count logs by level, and count logs by service, making it easy to monitor system health and identify problem areas.

Features

Filter logs by level (ERROR, WARN, INFO)

Count logs per level

Count logs per service

Handles clean and validated log entries safely

Example Usage
from log_analysis import filter_by_level, count_levels, count_services

logs = [
    "2026-02-05 08:11:20 | ERROR | db | DB timeout",
    "2026-02-05 08:11:21 | INFO | api | Request received",
    "2026-02-05 08:11:22 | WARN | disk | Disk almost full",
]

# Filter only ERROR logs
error_logs = filter_by_level(logs, "ERROR")

# Count logs by level
level_counts = count_levels(logs)

# Count logs by service
service_counts = count_services(logs)

Files

log_analysis.py — contains the three main functions.

test_log_analysis.py — example test script demonstrating functionality.

Requirements

Python 3.10+
