from llm.hf_client import hf_client


class GrammarCorrector:

    def apply_rules(self, text: str):
        # simple placeholder for now
        return []

    def correct_text(self, text: str):

        rule_based = self.apply_rules(text)

        llm_corrected = hf_client.correct_text(text)

        return {
            "rule_based": rule_based,
            "llm_corrected_text": llm_corrected
        }


grammar_corrector = GrammarCorrector()