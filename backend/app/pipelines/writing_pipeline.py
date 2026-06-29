from exams.dtz.rubric import dtz_rubric
from app.pipelines.dataset_loader import get_option
from feedback.feedback_generator import feedback_generator
from correction.grammar_corrector import grammar_corrector
from evaluation.llm_evaluator import llm_evaluator

class WritingPipeline:

    def evaluate(
        self,
        exam: str,
        module: str,
        task_id: int,
        option_id: int,
        text: str,
    ):

        option = get_option(exam, module, task_id, option_id)

        if option is None:
            return {"error": "Invalid option"}

        #score = dtz_rubric.score(text)
        score = llm_evaluator.evaluate(text=text, bullet_points=option["bullet_points"], option_type=option["type"])

        feedback = feedback_generator.generate_feedback(
            text=text,
            score=score,
            bullet_points=option["bullet_points"],
            option_type=option["type"],
        )
        correction = grammar_corrector.correct_text(text)

        return {
            "exam": exam,
            "module": module,
            "task_id": task_id,
            "option_id": option_id,
            "score": score,
            "evaluation": feedback,
            "correction": correction
        }


writing_pipeline = WritingPipeline()