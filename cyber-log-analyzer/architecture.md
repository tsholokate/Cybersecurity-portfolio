# Cybersecurity Log Analyzer — Architecture

## 1. Overview

The application is a local, single-user defensive security dashboard. Streamlit provides the user interface, pandas loads and processes CSV authentication records, and a separate detection module evaluates authentication activity.

## 2. High-level data flow

```text
CSV authentication log
        |
        v
Streamlit file uploader
        |
        v
CSV structure and content validation
        |
        v
pandas DataFrame
        |
        v
Detection engine (src/detection_engine.py)
        |
        +--> Repeated failed login detection
        |
        +--> Successful login after failed attempts
        |
        +--> Multiple accounts from one source IP
        |
        v
Severity classification
        |
        v
Combined alerts and dashboard metrics
        |
        +--> Alert table
        +--> Severity distribution chart
        +--> Authentication log records
```

## 3. Main components

### User interface — `app.py`

- Configures the Streamlit page.
- Loads the default sample authentication log.
- Accepts CSV uploads.
- Validates uploaded data before detection.
- Runs the detection functions.
- Displays alert counts, alert details, a severity chart, and log records.

### Detection engine — `src/detection_engine.py`

The application imports these functions:
- `detect_repeated_failed_logins()`
- `detect_success_after_failed_logins()`
- `detect_multiple_accounts_from_ip()`
- `classify_severity()`

### Data — `logs/`

Contains synthetic authentication CSV data used for demonstration and testing. Required fields are timestamp, username, source IP, event type, status, and device.

## 4. Alert severity

The dashboard classifies detections into severity levels. The tested scenarios produced Medium, High, and Critical alerts. Severity is assigned by the detection type through the classification function.

## 5. Technologies

- Python 3.14.4
- Streamlit 1.67.0
- pandas 3.1.1

## 6. Security and operational considerations

- Use synthetic or properly anonymised logs for demonstrations.
- Do not commit passwords, tokens, secrets, or sensitive production log data.
- Restrict access to uploaded logs because authentication records can contain sensitive information.
- Treat alerts as indicators for investigation, not proof of compromise.
- This prototype does not replace a production SIEM, centralised log collection, identity controls, or incident response procedures.
