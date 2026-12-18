def analyze_logs(logs):
    summary = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    errors = {}

    for log in logs:
        level, message = log.split(": ", 1)

        if level in summary:
            summary[level] += 1

        if level == "ERROR":
            errors[message] = errors.get(message, 0) + 1

    print("===== SERVER LOG REPORT =====")
    print("Total Logs:", len(logs))
    print("Information:", summary["INFO"])
    print("Warnings:", summary["WARNING"])
    print("Errors:", summary["ERROR"])

    print("\n===== ERROR DETAILS =====")

    for error, count in errors.items():
        print(f"{error}: {count} times")

    if errors:
        common_error = max(errors, key=errors.get)
        print("\nMost Common Error:", common_error)

    error_rate = summary["ERROR"] / len(logs) * 100 if logs else 0
    print(f"Error Rate: {error_rate:.2f}%")


server_logs = [
    "INFO: Server started",
    "INFO: User logged in",
    "ERROR: Database connection failed",
    "WARNING: High CPU usage",
    "ERROR: Invalid login attempt",
    "INFO: File uploaded",
    "ERROR: Database connection failed",
    "WARNING: Low disk space",
    "INFO: Backup completed",
    "ERROR: Database connection failed"
]

analyze_logs(server_logs)
