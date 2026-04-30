# Server Health Checker

A Python script that monitors server health by checking CPU usage and uptime status, then generates a report with alerts for any issues detected.

## What It Does

- Checks each server's CPU usage against configurable warning and critical thresholds
- Detects servers that are down
- Flags servers with high (75%+) or critical (90%+) CPU usage
- Outputs a health report to the terminal or saves it to a log file

## How to Run

No dependencies to install — uses Python standard library only.

```bash
python Server_health_checker.py
```

To switch between terminal output and file output, the script includes both versions of the report function. Comment/uncomment the relevant block in the file.

## Sample Output

```
Server Health Report:
web-01 is HEALTHY with CPU usage at 45%
web-02 CPU usage is critical - alert! 92%
db-01 is DOWN - alert!
db-02 CPU usage is high: 78%
End of Report.
```

## Configuration

Thresholds can be adjusted at the top of the script:

```python
CPU_WARNING_THRESHOLD = 75
CPU_CRITICAL_THRESHOLD = 90
```

## Technologies Used

- Python 3
- No external libraries required

## Real World Application

This script simulates the kind of threshold-based server monitoring used in cloud platforms like AWS CloudWatch. It is designed to be extended with:

- **boto3** — to pull real EC2 instance metrics instead of simulated data
- **AWS SNS** — to send alerts via email or SMS
- **AWS Lambda + EventBridge** — to run the script on a schedule without managing a server

