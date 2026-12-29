import json
import re
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


AUDIT_FILE = Path(__file__).parent / "audit_logs" / "audit.jsonl"


def mask_emails(value):
    if isinstance(value, dict):
        return {
            key: mask_emails(item)
            for key, item in value.items()
        }

    if isinstance(value, list):
        return [mask_emails(item) for item in value]

    if isinstance(value, str):
        return re.sub(
            r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
            '***@***.***',
            value
        )

    return value


class AuditLogger:

    def __init__(self):
        self.run_id = str(uuid4())
        AUDIT_FILE.parent.mkdir(parents=True, exist_ok=True)

    def log(
        self,
        step,
        thought,
        action,
        action_input,
        observation,
        tokens=0
    ):
        record = {
            "run_id": self.run_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "step": step,
            "thought": thought,
            "action": action,
            "action_input": action_input,
            "observation": observation,
            "tokens": tokens
        }

        safe_record = mask_emails(record)

        with AUDIT_FILE.open("a", encoding="utf-8") as file:
            file.write(json.dumps(safe_record) + "\n")

        return safe_record

    def print_trail(self):
        print("\n========== FULL AUDIT TRAIL ==========")

        if not AUDIT_FILE.exists():
            print("No audit records found.")
            return

        with AUDIT_FILE.open("r", encoding="utf-8") as file:
            for line in file:
                record = json.loads(line)

                if record["run_id"] == self.run_id:
                    print(json.dumps(record, indent=2))

        print("========== END AUDIT TRAIL ==========")
