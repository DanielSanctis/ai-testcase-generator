from __future__ import annotations
import pandas as pd
from typing import Dict, List

def _flatten_cases(batch: Dict):
    """Return (cases_df, steps_df) from JSON batch."""
    rows_cases, rows_steps = [], []
    for tc in batch["cases"]:
        rows_cases.append({
            "id": tc["id"],
            "title": tc["title"],
            "requirement_id": tc.get("requirement_id"),
            "type": tc["type"],
            "priority": tc["priority"],
            "preconditions": tc.get("preconditions"),
            "postconditions": tc.get("postconditions"),
            "tags": ",".join(tc.get("tags", [])),
        })
        for s in tc["steps"]:
            rows_steps.append({
                "test_case_id": tc["id"],
                "step_number": s["number"],
                "action": s["action"],
                "expected": s["expected"],
                "data": s.get("data"),
            })
    return pd.DataFrame(rows_cases), pd.DataFrame(rows_steps)

def export_csv(batch: Dict, out_dir: str):
    cases_df, steps_df = _flatten_cases(batch)
    cases_df.to_csv(f"{out_dir}/test_cases.csv", index=False)
    steps_df.to_csv(f"{out_dir}/test_steps.csv", index=False)
    return f"{out_dir}/test_cases.csv", f"{out_dir}/test_steps.csv"

def export_excel(batch: Dict, out_path: str):
    cases_df, steps_df = _flatten_cases(batch)
    with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
        cases_df.to_excel(writer, sheet_name="cases", index=False)
        steps_df.to_excel(writer, sheet_name="steps", index=False)
    return out_path
