class DTZWritingRubric:

    def score(self, text: str):

        words = len(text.split())

        task_completion = 1
        coherence = 1
        appropriateness = 1
        grammar_vocab = 1

        if words > 30:
            task_completion = 2
            coherence = 2

        if words > 60:
            appropriateness = 2
            grammar_vocab = 2

        total = (
            task_completion
            + coherence
            + appropriateness
            + grammar_vocab
        )

        return {
            "task_completion": task_completion,
            "coherence": coherence,
            "appropriateness": appropriateness,
            "grammar_vocab": grammar_vocab,
            "total": total,
        }


dtz_rubric = DTZWritingRubric()