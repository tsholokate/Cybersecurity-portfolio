import pandas as pd

from src.detection_engine import (
    detect_repeated_failed_logins,
    detect_success_after_failed_logins,
    detect_multiple_accounts_from_ip,
    classify_severity
)

# Load authentication logs
df = pd.read_csv("logs/sample_authentication_logs.csv")

print("\n========== CYBERSECURITY LOG ANALYZER ==========")


# Detection Rule 1
print("\n[DETECTION 1] Repeated Failed Login Attempts")

failed_login_alerts = detect_repeated_failed_logins(df)

if failed_login_alerts.empty:
    print("No suspicious activity detected.")
else:
    failed_login_alerts = failed_login_alerts.copy()
    failed_login_alerts["severity"] = classify_severity(
        "repeated_failed_logins"
    )
    print(failed_login_alerts.to_string(index=False))


# Detection Rule 2
print("\n[DETECTION 2] Successful Login After Repeated Failures")

successful_login_alerts = detect_success_after_failed_logins(df)

if successful_login_alerts.empty:
    print("No suspicious activity detected.")
else:
    successful_login_alerts = successful_login_alerts.copy()
    successful_login_alerts["severity"] = classify_severity(
        "successful_login_after_failures"
    )
    print(successful_login_alerts.to_string(index=False))


# Detection Rule 3
print("\n[DETECTION 3] Multiple Accounts Targeted From One IP")

multiple_account_alerts = detect_multiple_accounts_from_ip(df)

if multiple_account_alerts.empty:
    print("No suspicious activity detected.")
else:
    multiple_account_alerts = multiple_account_alerts.copy()
    multiple_account_alerts["severity"] = classify_severity(
        "multiple_accounts_targeted"
    )
    print(multiple_account_alerts.to_string(index=False))


print("\n========== ANALYSIS COMPLETE ==========")


# Combine all detection alerts into one DataFrame
all_alerts = pd.concat([
    failed_login_alerts,
    successful_login_alerts,
    multiple_account_alerts
], ignore_index=True)

# Calculate total number of alerts
total_alerts = len(all_alerts)

print("\n========== ALERT SUMMARY ==========")
print(f"Total Alerts: {total_alerts}")

# Count alerts by severity
medium_alerts = (all_alerts["severity"] == "Medium").sum()
high_alerts = (all_alerts["severity"] == "High").sum()
critical_alerts = (all_alerts["severity"] == "Critical").sum()

print("\nSeverity Breakdown:")
print(f"Medium: {medium_alerts}")
print(f"High: {high_alerts}")
print(f"Critical: {critical_alerts}")

# Verify severity counts
severity_total = medium_alerts + high_alerts + critical_alerts

print(f"\nSeverity Count Check: {severity_total} / {total_alerts}")

# Identify alerts with missing or unknown severity
unclassified_alerts = all_alerts[
    ~all_alerts["severity"].isin(["Low", "Medium", "High", "Critical"])
]

print(f"Unclassified Alerts: {len(unclassified_alerts)}")
