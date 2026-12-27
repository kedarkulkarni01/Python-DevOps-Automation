# Python for DevOps Automation

Practical Python utilities for cloud operations, infrastructure checks, and repeatable DevOps workflows.

## Projects
- **AWS EC2 inventory** — list instances across a selected AWS region using Boto3.
- **HTTP health check** — check service endpoints and return a non-zero exit code on failure.
- **Disk usage alert** — report filesystems that cross a configurable threshold.

## Quick start
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/ec2_inventory.py --region ap-south-1
```

AWS credentials should be supplied through an IAM role, AWS profile, or environment variables. Never commit credentials.

## Repository layout
```text
scripts/       Automation scripts
tests/         Unit tests
requirements.txt
```

## Safety
Use least-privilege IAM permissions. Test scripts in a sandbox account before production use.

## Author
Kedar Kulkarni · [GitHub](https://github.com/kedarkulkarni01)
