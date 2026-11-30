# Cybersecurity Log Analyzer

A Python and Streamlit-based defensive security dashboard for reviewing authentication logs and identifying suspicious login activity.

## Project status

The dashboard has been developed and tested locally. This folder currently contains project documentation; the application source code and sample data still need to be added from the local project directory.

## Features

- Upload authentication logs in CSV format.
- Validate required columns: `timestamp`, `username`, `source_ip`, `event_type`, `status`, and `device`.
- Reject empty files, missing required columns, blank required fields, malformed row widths, and invalid timestamps.
- Detect repeated failed login attempts.
- Detect a successful login after repeated failed attempts.
- Detect multiple accounts targeted from one source IP.
- Classify detected alerts by severity.
- Display alert metrics, a severity chart, detected alerts, and authentication records.

## Technology

- Python
- pandas
- Streamlit

## Run locally

1. Create and activate a Python virtual environment.
2. Install dependencies from `requirements.txt`.
3. Run the dashboard:

   ```powershell
   python -m streamlit run app.py
   ```

The local application expects the sample authentication log at `logs/sample_authentication_logs.csv`.

## Project structure

```text
cyber-log-analyzer/
├── app.py
├── main.py
├── requirements.txt
├── src/
│   └── detection_engine.py
├── logs/
│   └── sample_authentication_logs.csv
├── reports/
│   └── testing-report.md
├── README.md
└── architecture.md
```

Do not commit the virtual environment, credentials, or sensitive real authentication logs.

## Documentation

- [Testing report](reports/testing-report.md)
- [Architecture](architecture.md)

## Limitations

This is a learning and demonstration project using sample authentication data. It is not a production SIEM and should not be used as the sole control for real security monitoring.
