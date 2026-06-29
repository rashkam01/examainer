import json
from llm.hf_client import hf_client, ollama_client


class LLMEvaluator:

    def evaluate(self, text: str, bullet_points: list, option_type: str):

        bullet_text = "\n".join([f"- {bp}" for bp in bullet_points])

        prompt = f"""
Evaluate the German text and return JSON.
 
Example 1:
Bullet Points:
- Describe the problem
- When it started
- Ask for repair
 
Text: Das Fenster ist kaputt. Es war gestern. Bitte reparieren.
 
Output: {{"task_completion": 3, "coherence": 2, "appropriateness": 3, "grammar_vocab": 2, "total": 10, "level": "B1"}}
 
Example 2:
Bullet Points:
- Where you went
- Who you met
- What you did
 
Text: Ich gehen park mit freund.
 
Output: {{"task_completion": 2, "coherence": 1, "appropriateness": 2, "grammar_vocab": 1, "total": 6, "level": "A2"}}
 
Now evaluate:
Bullet Points:
{bullet_text}
 
Text:
{text}
 
Output: {{
"""

        raw_output = ollama_client.generate(prompt)

        # 🔥 CLEAN OUTPUT (important)
        cleaned = raw_output.strip()

        # Remove common junk
        cleaned = cleaned.replace("```json", "").replace("```", "").strip()

        try:
            parsed = json.loads(cleaned)
            return parsed

        except Exception as e:
            return {
                "task_completion": 1,
                "coherence": 1,
                "appropriateness": 1,
                "grammar_vocab": 1,
                "total": 4,
                "level": "A1",
                "error": "LLM parsing failed",
                "raw_output": raw_output
            }

llm_evaluator = LLMEvaluator()
