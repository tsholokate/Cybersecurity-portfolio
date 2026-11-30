
import io
import csv
from pathlib import Path

import streamlit as st
import pandas as pd

from src.detection_engine import (
    detect_repeated_failed_logins,
    detect_success_after_failed_logins,
    detect_multiple_accounts_from_ip,
    classify_severity
)


# Dashboard page configuration
st.set_page_config(
    page_title="Cybersecurity Threat Dashboard",
    page_icon="🛡️",
    layout="wide"
)


# Dashboard title
st.title("🛡️ Cybersecurity Threat Monitoring Dashboard")

st.write(
    "Monitor authentication activity and identify suspicious behaviour."
)

st.divider()


# Dashboard status
st.subheader("Security Monitoring Overview")
st.info("Cybersecurity Log Analyzer dashboard initialized.")


# Load default authentication logs
PROJECT_DIR = Path(__file__).resolve().parent
df = pd.read_csv(PROJECT_DIR / "logs" / "sample_authentication_logs.csv")


# Allow users to upload authentication log files
st.subheader("Upload Authentication Logs")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    key="authentication_log_upload"
)


# Process and validate uploaded authentication logs
if uploaded_file is not None:

    try:
        file_bytes = uploaded_file.getvalue()

        # Check whether the file contains data
        if not file_bytes.strip():
            st.error(
                "The uploaded CSV file is empty. "
                "Please upload a valid CSV file."
            )
            st.stop()

        # Decode the uploaded file
        csv_text = file_bytes.decode("utf-8-sig")

        # Check the CSV structure before using pandas
        csv_reader = csv.reader(
            io.StringIO(csv_text, newline="")
        )

        header = next(csv_reader, None)

        if not header:
            st.error(
                "The uploaded CSV file is empty. "
                "Please upload a valid CSV file."
            )
            st.stop()

        required_columns = [
            "timestamp",
            "username",
            "source_ip",
            "event_type",
            "status",
            "device"
        ]

        # Check for required columns
        if not all(column in header for column in required_columns):
            st.error(
                "Invalid CSV file. Required columns are missing."
            )
            st.stop()

        # Check that every row has the correct number of fields
        expected_fields = len(header)

        for row_number, row in enumerate(csv_reader, start=2):

            # Ignore completely blank lines
            if not row:
                continue

            if len(row) != expected_fields:
                st.error(
                    f"Invalid CSV file. Row {row_number} "
                    f"contains {len(row)} fields, but the header "
                    f"contains {expected_fields} fields."
                )
                st.stop()

        # Read the validated CSV file
        uploaded_df = pd.read_csv(
            io.BytesIO(file_bytes)
        )

        # Check for missing values in required columns
        if uploaded_df[required_columns].isnull().any().any() or (
            uploaded_df[required_columns]
            .astype(str)
            .apply(lambda column: column.str.strip().eq(""))
            .any()
            .any()
        ):
            st.error(
                "Invalid CSV file. Some required fields "
                "contain missing values."
            )
            st.stop()

        # Validate timestamp values
        parsed_timestamps = pd.to_datetime(
            uploaded_df["timestamp"],
            errors="coerce"
        )

        if parsed_timestamps.isnull().any():
            st.error(
                "Invalid CSV file. One or more timestamps "
                "have an incorrect date or time format."
            )
            st.stop()

        # Use uploaded logs for detection
        df = uploaded_df

        st.success("Log file uploaded successfully!")

    except UnicodeDecodeError:
        st.error(
            "Invalid CSV file. The file encoding could not be read."
        )
        st.stop()

    except csv.Error:
        st.error(
            "The uploaded CSV file contains malformed CSV data."
        )
        st.stop()

    except pd.errors.EmptyDataError:
        st.error(
            "The uploaded CSV file is empty. "
            "Please upload a valid CSV file."
        )
        st.stop()

    except pd.errors.ParserError:
        st.error(
            "The uploaded CSV file could not be read. "
            "Please check its format."
        )
        st.stop()


# Run security detection rules on the selected logs
failed_login_alerts = detect_repeated_failed_logins(df)

successful_login_alerts = detect_success_after_failed_logins(df)

multiple_account_alerts = detect_multiple_accounts_from_ip(df)


# Assign severity levels to detected alerts
if not failed_login_alerts.empty:
    failed_login_alerts = failed_login_alerts.copy()
    failed_login_alerts["severity"] = classify_severity(
        "repeated_failed_logins"
    )

if not successful_login_alerts.empty:
    successful_login_alerts = successful_login_alerts.copy()
    successful_login_alerts["severity"] = classify_severity(
        "successful_login_after_failures"
    )

if not multiple_account_alerts.empty:
    multiple_account_alerts = multiple_account_alerts.copy()
    multiple_account_alerts["severity"] = classify_severity(
        "multiple_accounts_targeted"
    )


# Combine all detection alerts into one DataFrame
all_alerts = pd.concat(
    [
        failed_login_alerts,
        successful_login_alerts,
        multiple_account_alerts
    ],
    ignore_index=True
)


# Ensure the severity column exists
if "severity" not in all_alerts.columns:
    all_alerts["severity"] = pd.Series(dtype="object")


# Dashboard security metrics
st.divider()
st.subheader("Threat Detection Summary")

total_alerts = len(all_alerts)

medium_alerts = (all_alerts["severity"] == "Medium").sum()
high_alerts = (all_alerts["severity"] == "High").sum()
critical_alerts = (all_alerts["severity"] == "Critical").sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Alerts", total_alerts)
col2.metric("Medium", medium_alerts)
col3.metric("High", high_alerts)
col4.metric("Critical", critical_alerts)


# Display detected security alerts
st.divider()
st.subheader("Detected Security Alerts")

if all_alerts.empty:
    st.success("No suspicious authentication activity detected.")
else:
    st.dataframe(
        all_alerts,
        use_container_width=True,
        hide_index=True
    )


# Visualize alert severity distribution
st.divider()
st.subheader("Alert Severity Distribution")

severity_data = pd.DataFrame({
    "Severity": ["Medium", "High", "Critical"],
    "Number of Alerts": [
        medium_alerts,
        high_alerts,
        critical_alerts
    ]
})

st.bar_chart(
    severity_data,
    x="Severity",
    y="Number of Alerts"
)


# Display authentication log records
st.divider()
st.subheader("Authentication Log Records")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)
