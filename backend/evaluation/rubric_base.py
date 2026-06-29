class DTZRubric:

    def __init__(self):
        self.bullet_keywords = {
            "Warum Sie einen Erste-Hilfe-Kurs machen möchten": ["kurs", "lernen", "hilfe"],
            "Ihre Erfahrungen": ["erfahrung", "gemacht", "schon"],
            "Dauer und Termine": ["dauer", "termin", "wann"],
            "Kosten": ["kosten", "preis", "gebühr"]
        }

    # ------------------------
    # 1. Task Completion
    # ------------------------
    def score_task_completion(self, text: str, bullet_points: list):

        text_lower = text.lower()
        covered = 0

        for point in bullet_points:
            keywords = self.bullet_keywords.get(point, [])
            if any(word in text_lower for word in keywords):
                covered += 1

        if covered >= 3:
            return 3
        elif covered >= 2:
            return 2
        else:
            return 1

    # ------------------------
    # 2. Coherence
    # ------------------------
    def score_coherence(self, text: str):

        connectors = ["und", "weil", "deshalb", "außerdem"]
        sentences = text.split(",")

        if any(conn in text.lower() for conn in connectors) and len(sentences) > 1:
            return 3
        elif len(sentences) > 1:
            return 2
        else:
            return 1

    # ------------------------
    # 3. Appropriateness
    # ------------------------
    def score_appropriateness(self, text: str, option_type: str):

        text_lower = text.lower()

        if option_type == "formal":
            if "sehr geehrte" in text_lower:
                return 3
            elif "hallo" in text_lower:
                return 1
            else:
                return 2

        if option_type == "informal":
            if "hallo" in text_lower or "lieber" in text_lower:
                return 3
            elif "sehr geehrte" in text_lower:
                return 1
            else:
                return 2

        return 2

    # ------------------------
    # 4. Grammar & Vocabulary
    # ------------------------
    def score_grammar(self, text: str):

        words = text.split()

        if len(words) < 5:
            return 1

        if len(words) > 12:
            return 3

        return 2

    # ------------------------
    # FINAL SCORE
    # ------------------------
    def score(self, text: str, bullet_points: list, option_type: str):

        task = self.score_task_completion(text, bullet_points)
        coherence = self.score_coherence(text)
        appropriateness = self.score_appropriateness(text, option_type)
        grammar = self.score_grammar(text)

        total = task + coherence + appropriateness + grammar

        return {
            "task_completion": task,
            "coherence": coherence,
            "appropriateness": appropriateness,
            "grammar_vocab": grammar,
            "total": total
        }


dtz_rubric = DTZRubric()