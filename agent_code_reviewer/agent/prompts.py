FIX_PROMPT_TEMPLATE = """Fix this security vulnerability and respond with ONLY a JSON object.

Vulnerability: {vulnerability_type}
Code: {code_snippet}

Return exactly this JSON format:
{{"rationale": "why this is dangerous", "fixed_code": "the secure version of the code", "confidence": 85}}"""
