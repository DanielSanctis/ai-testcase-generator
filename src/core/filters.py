from typing import Dict, List, Optional

def filter_batch(batch: Dict, types: Optional[List[str]] = None, priorities: Optional[List[str]] = None) -> Dict:
    if not types and not priorities:
        return batch
    filtered = []
    for tc in batch["cases"]:
        ok_type = (not types) or (tc["type"] in types)
        ok_prio = (not priorities) or (tc["priority"] in priorities)
        if ok_type and ok_prio:
            filtered.append(tc)
    return {"feature": batch["feature"], "notes": batch.get("notes"), "cases": filtered}
