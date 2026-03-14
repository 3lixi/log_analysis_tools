# log_analysis.py

def filter_by_level(lines, wanted_level):
    """Return a list of log lines that match the wanted level."""
    result = []
    for line in lines:
        parts = line.split("|")
        if len(parts) != 4:
            continue
        level = parts[1].strip()
        if level.upper() == wanted_level.upper():
            result.append(line)
    return result


def count_levels(lines):
    """Return a dictionary counting logs per level."""
    counts = {}
    for line in lines:
        parts = line.split("|")
        if len(parts) != 4:
            continue
        level = parts[1].strip().upper()
        counts[level] = counts.get(level, 0) + 1
    return counts


def count_services(lines):
    """Return a dictionary counting logs per service."""
    counts = {}
    for line in lines:
        parts = line.split("|")
        if len(parts) != 4:
            continue
        service = parts[2].strip()
        counts[service] = counts.get(service, 0) + 1
    return counts


# ------------------- Test Script -------------------

if __name__ == "__main__":
    sample_logs = [
        "2026-02-05 08:11:20 | ERROR | db | DB timeout",
        "2026-02-05 08:11:21 | INFO | api | Request received",
        "2026-02-05 08:11:22 | WARN | disk | Disk almost full",
        "2026-02-05 08:11:23 | ERROR | api | Failed request",
        "2026-02-05 08:11:24 | INFO | auth | User login",
        "2026-02-05 08:11:25 | WARN | api | Slow response"
    ]

    print("---- Filter ERROR logs ----")
    errors = filter_by_level(sample_logs, "ERROR")
    for e in errors:
        print(e)

    print("\n---- Count logs by level ----")
    level_counts = count_levels(sample_logs)
    print(level_counts)

    print("\n---- Count logs by service ----")
    service_counts = count_services(sample_logs)
    print(service_counts)
