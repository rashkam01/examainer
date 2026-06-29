class FeedbackGenerator:

    def estimate_level(self, total_score: int) -> str:
        if total_score <= 4:
            return "A1"
        elif total_score <= 8:
            return "A2"
        else:
            return "B1"

    def check_missing_bullet_points(self, text: str, bullet_points: list) -> list:
        missing = []

        text_lower = text.lower()

        for point in bullet_points:
            # simple keyword-based heuristic
            keywords = point.lower().split()

            if not any(word in text_lower for word in keywords):
                missing.append(point)

        return missing

    def check_tone(self, text: str, expected_type: str) -> str:
        text_lower = text.lower()

        if expected_type == "formal":
            if "hallo" in text_lower or "lieber" in text_lower:
                return "Informal tone used instead of formal"
        elif expected_type == "informal":
            if "sehr geehrte" in text_lower:
                return "Formal tone used instead of informal"

        return "Tone is appropriate"

    def grammar_feedback(self, grammar_score: int) -> str:
        if grammar_score == 1:
            return "Frequent grammar mistakes affecting readability"
        elif grammar_score == 2:
            return "Some grammar mistakes, but understandable"
        else:
            return "Grammar is mostly correct"

    def generate_feedback(
        self,
        text: str,
        score: dict,
        bullet_points: list,
        option_type: str,
    ) -> dict:

        total_score = score["total"]

        level = self.estimate_level(total_score)

        feedback = []
        suggestions = []

        # Missing bullet points
        missing_points = self.check_missing_bullet_points(
            text, bullet_points
        )

        if missing_points:
            feedback.append(
                f"You did not address all required points: {missing_points}"
            )
            suggestions.append(
                "Make sure to cover all bullet points in your response"
            )

        # Tone check
        tone_result = self.check_tone(text, option_type)
        if "instead" in tone_result:
            feedback.append(tone_result)
            suggestions.append(
                "Use correct formal or informal greeting and tone"
            )

        # Grammar feedback
        grammar_msg = self.grammar_feedback(score["grammar_vocab"])
        feedback.append(grammar_msg)

        if score["grammar_vocab"] < 3:
            suggestions.append(
                "Improve sentence structure and verb conjugation"
            )

        # Coherence
        if score["coherence"] < 2:
            feedback.append("Text lacks clear structure or flow")
            suggestions.append(
                "Use linking words like 'und', 'weil', 'deshalb'"
            )

        # Task completion
        if score["task_completion"] < 2:
            feedback.append("Task is not fully completed")
            suggestions.append(
                "Expand your answer and include more details"
            )

        return {
            "level_estimate": level,
            "feedback": feedback,
            "suggestions": suggestions,
        }


feedback_generator = FeedbackGenerator()