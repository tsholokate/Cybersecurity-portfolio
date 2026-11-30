import pandas as pd


def detect_repeated_failed_logins(df, threshold=5):
    """
    Detect repeated failed login attempts
    from the same IP address against the same username.
    """

    failed_logins = df[df["status"] == "failed"]

    suspicious_activity = (
        failed_logins
        .groupby(["username", "source_ip"])
        .size()
        .reset_index(name="failed_attempts")
    )

    alerts = suspicious_activity[
        suspicious_activity["failed_attempts"] >= threshold
    ]

    return alerts


def detect_success_after_failed_logins(df, threshold=5):
    """
    Detect successful logins that occur after
    repeated failed attempts from the same IP
    against the same username.
    """

    data = df.copy()
    data["timestamp"] = pd.to_datetime(data["timestamp"])

    data = data.sort_values("timestamp")

    alerts = []

    for (username, source_ip), group in data.groupby(
        ["username", "source_ip"]
    ):
        failed_attempts = 0

        for _, event in group.iterrows():

            if event["status"] == "failed":
                failed_attempts += 1

            elif event["status"] == "success":

                if failed_attempts >= threshold:
                    alerts.append({
                        "username": username,
                        "source_ip": source_ip,
                        "failed_attempts": failed_attempts,
                        "successful_login": event["timestamp"],
                        "device": event["device"]
                    })

                failed_attempts = 0

    return pd.DataFrame(alerts)


def detect_multiple_accounts_from_ip(df, threshold=3):
    """
    Detect source IP addresses attempting
    to access multiple different accounts.
    """

    failed_logins = df[df["status"] == "failed"]

    suspicious_ips = (
        failed_logins
        .groupby("source_ip")["username"]
        .nunique()
        .reset_index(name="targeted_accounts")
    )

    alerts = suspicious_ips[
        suspicious_ips["targeted_accounts"] >= threshold
    ]

    return alerts


def classify_severity(detection_type):
    """
    Assign a severity level based on the type of detection.
    """

    severity_levels = {
        "repeated_failed_logins": "Medium",
        "multiple_accounts_targeted": "High",
        "successful_login_after_failures": "Critical"
    }

    return severity_levels.get(detection_type, "Low")
