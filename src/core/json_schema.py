TEST_CASES_JSON_SCHEMA = {
    "name": "test_case_batch",
    "strict": True,
    "schema": {
        "type": "object",
        "properties": {
            "feature": {"type": "string"},
            "notes": {"type": "string"},
            "cases": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "title": {"type": "string"},
                        "requirement_id": {"type": "string"},
                        "type": {"type": "string", "enum": ["positive", "negative", "boundary"]},
                        "priority": {"type": "string", "enum": ["P0", "P1", "P2"]},
                        "preconditions": {"type": "string"},
                        "postconditions": {"type": "string"},
                        "tags": {"type": "array", "items": {"type": "string"}},
                        "steps": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "number": {"type": "integer", "minimum": 1},
                                    "action": {"type": "string"},
                                    "expected": {"type": "string"},
                                    "data": {"type": "string"}
                                },
                                "required": ["number", "action", "expected"],
                                "additionalProperties": False
                            },
                            "minItems": 1
                        }
                    },
                    "required": ["id", "title", "type", "priority", "steps"],
                    "additionalProperties": False
                },
                "minItems": 1
            }
        },
        "required": ["feature", "cases"],
        "additionalProperties": False
    }
}
