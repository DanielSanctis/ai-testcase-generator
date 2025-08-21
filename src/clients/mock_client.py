from typing import Dict

def generate_with_mock(feature: str, stories_text: str, instructions: str) -> Dict:
    # Minimal deterministic sample to allow offline demo.
    return {
        "feature": feature,
        "notes": "Mock data; replace by OpenAI output in online mode.",
        "cases": [
            {
                "id": "LOGIN-001",
                "title": "Login with valid email and password",
                "requirement_id": "US-01",
                "type": "positive",
                "priority": "P0",
                "preconditions": "User exists with known credentials",
                "postconditions": "User session active",
                "tags": ["smoke", "regression"],
                "steps": [
                    {"number": 1, "action": "Open login page", "expected": "Login form is visible"},
                    {"number": 2, "action": "Enter valid email and password", "expected": "Credentials accepted"},
                    {"number": 3, "action": "Click Login", "expected": "Redirected to account dashboard"}
                ]
            },
            {
                "id": "LOGIN-002",
                "title": "Login with wrong password shows error",
                "requirement_id": "US-01",
                "type": "negative",
                "priority": "P0",
                "preconditions": "User exists",
                "postconditions": "No session created",
                "tags": ["regression"],
                "steps": [
                    {"number": 1, "action": "Open login page", "expected": "Login form is visible"},
                    {"number": 2, "action": "Enter valid email and WRONG password", "expected": "Authentication fails"},
                    {"number": 3, "action": "Click Login", "expected": "Error message displayed and user stays on page"}
                ]
            }
        ]
    }
