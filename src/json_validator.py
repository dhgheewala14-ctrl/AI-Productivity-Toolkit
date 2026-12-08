
import json

def validate_json(json_text):
    try:
        data = json.loads(json_text)

        required_fields = [
            "name",
            "email",
            "skills",
            "experience_level"
        ]

        for field in required_fields:
            if field not in data:
                return f"Missing field: {field}"

        return "JSON validation successful!"

    except json.JSONDecodeError as error:
        return f"Invalid JSON: {error}"


sample_data = """
{
    "name": "Dhruv",
    "email": "dhruv@example.com",
    "skills": ["Java", "Python", "SQL"],
    "experience_level": "Beginner"
}
"""

print(validate_json(sample_data))
