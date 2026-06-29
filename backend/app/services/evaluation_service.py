from app.pipelines.writing_pipeline import writing_pipeline


class EvaluationService:

    def evaluate_text(
        self,
        exam: str,
        module: str,
        task_id: int,
        option_id: int,
        text: str,
    ):

        return writing_pipeline.evaluate(
            exam=exam,
            module=module,
            task_id=task_id,
            option_id=option_id,
            text=text,
        )


evaluation_service = EvaluationService()