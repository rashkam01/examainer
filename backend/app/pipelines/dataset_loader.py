import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]


def load_exam_prompts(exam: str):

    path = BASE_DIR / "exams" / exam / "prompts.json"

    with open(path, "r") as f:
        return json.load(f)


def get_task(
    exam: str,
    module: str,
    task_id: int,
):

    prompts = load_exam_prompts(exam)

    for exam_block in prompts:

        if exam_block["module"] != module:
            continue

        for task in exam_block["tasks"]:
            if task["task_id"] == task_id:
                return task

    return None


def get_option(
    exam: str,
    module: str,
    task_id: int,
    option_id: int,
):

    task = get_task(exam, module, task_id)

    if not task:
        return None

    for option in task["options"]:
        if option["option_id"] == option_id:
            return option

    return None