# Cybersecurity Log Analyzer — Testing Report

## 1. Objective

Verify that the dashboard detects the selected suspicious authentication patterns and handles valid and invalid CSV uploads without an unhandled parsing failure.

## 2. Test environment

- Operating system: Windows
- Python: 3.14.4
- Streamlit: 1.67.0
- pandas: 3.1.1
- Interface: Streamlit dashboard running locally

## 3. Test cases and observed results

| ID | Test | Expected behaviour | Observed result | Status |
|---|---|---|---|---|
| T01 | Repeated failed logins | Detect repeated failures for the same account and source IP | Detection was observed in the dashboard | Passed |
| T02 | Successful login after repeated failures | Raise an alert when a successful login follows repeated failures | Detection was observed in the dashboard | Passed |
| T03 | Multiple accounts from one IP | Detect multiple accounts targeted from one source IP | Three accounts from one IP were detected and classified High | Passed |
| T04 | Empty CSV | Reject an empty upload with a clear validation message | “The uploaded CSV file is empty. Please upload a valid CSV file.” | Passed |
| T05 | Malformed CSV row width | Reject a row with a different number of fields than the header | “Invalid CSV file. Row 2 contains 7 fields, but the header contains 6 fields.” | Passed |
| T06 | Normal authentication activity | Process normal successful logins without generating alerts | Upload succeeded; Total, Medium, High, and Critical alerts were all 0 | Passed |
| T07 | Regression test | Confirm the original detections still work after validation changes | Total alerts: 2; Medium: 1; High: 0; Critical: 1 | Passed |

## 4. Validation behaviour

The upload validation checks:
- Whether the uploaded file is empty.
- Whether all required columns are present.
- Whether each non-empty CSV row has the same number of fields as the header.
- Whether required fields contain missing or blank values.
- Whether timestamps can be parsed as datetimes.

The malformed CSV test initially exposed a defect: pandas accepted a row containing an extra field, and the detection engine later failed while parsing a shifted timestamp value. A structural CSV row-width check was added before pandas processing and detection. The same test then produced the expected validation error.

## 5. Regression test details

The regression dataset contained five failed login events followed by one successful login for the same account and source IP. The dashboard displayed:
- Total alerts: 2
- Medium: 1
- High: 0
- Critical: 1

## 6. Conclusion

All seven recorded test activities passed in the local dashboard. The tests provide evidence of the three configured detection behaviours, CSV upload validation, handling of normal activity without alerts, and continued detection after the validation changes.

## 7. Scope and limitations

- Testing used synthetic sample CSV data, not live production authentication logs.
- Passing these tests does not establish production readiness or guarantee detection of every attack.
- Further tests should cover boundary conditions, duplicate events, timezone handling, large files, unexpected status values, and additional malformed input patterns.
- Screenshots and test datasets should be added to the repository after review. Do not include real credentials or sensitive authentication records.
