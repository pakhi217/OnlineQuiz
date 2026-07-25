import json
import os
import random
import uuid
from dataclasses import dataclass, field
from typing import List, Dict, Optional

QUESTIONS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "questions.json")

DEFAULT_TIME_PER_QUESTION = {"Easy": 30, "Medium": 25, "Hard": 20}


@dataclass
class Question:
    id: str
    question: str
    options: List[str]
    answer_index: int
    explanation: str = ""

    def is_correct(self, selected_index: Optional[int]) -> bool:
        return selected_index is not None and selected_index == self.answer_index


class QuestionBank:

    def __init__(self, path: str = QUESTIONS_PATH):
        self.path = path
        self._data = self._load()

    def _load(self) -> Dict:
        if not os.path.exists(self.path):
            return {}
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    def reload(self):
        self._data = self._load()

    def categories(self) -> List[str]:
        return sorted(self._data.keys())

    def difficulties(self, category: str) -> List[str]:
        order = ["Easy", "Medium", "Hard"]
        present = self._data.get(category, {}).keys()
        return [d for d in order if d in present]

    def count(self, category: str, difficulty: str) -> int:
        return len(self._data.get(category, {}).get(difficulty, []))

    def get_questions(self, category: str, difficulty: str) -> List[Dict]:
        return list(self._data.get(category, {}).get(difficulty, []))

    def all_questions_flat(self) -> List[Dict]:
        flat = []
        for cat, diffs in self._data.items():
            for diff, qs in diffs.items():
                for qq in qs:
                    row = dict(qq)
                    row["category"] = cat
                    row["difficulty"] = diff
                    flat.append(row)
        return flat

    def add_category(self, category: str):
        if category not in self._data:
            self._data[category] = {"Easy": [], "Medium": [], "Hard": []}
            self._save()

    def add_question(self, category: str, difficulty: str, question: str,
                      options: List[str], answer_index: int, explanation: str = ""):
        self._data.setdefault(category, {}).setdefault(difficulty, [])
        new_q = {
            "id": f"q_{uuid.uuid4().hex[:8]}",
            "question": question,
            "options": options,
            "answer_index": answer_index,
            "explanation": explanation,
        }
        self._data[category][difficulty].append(new_q)
        self._save()
        return new_q["id"]

    def update_question(self, category: str, difficulty: str, question_id: str, **fields):
        qs = self._data.get(category, {}).get(difficulty, [])
        for qq in qs:
            if qq["id"] == question_id:
                qq.update({k: v for k, v in fields.items() if v is not None})
                self._save()
                return True
        return False

    def delete_question(self, category: str, difficulty: str, question_id: str):
        qs = self._data.get(category, {}).get(difficulty, [])
        self._data[category][difficulty] = [q for q in qs if q["id"] != question_id]
        self._save()


class QuizSession:

    def __init__(self, category: str, difficulty: str, questions: List[Dict], num_questions: int = 5):
        self.category = category
        self.difficulty = difficulty
        pool = list(questions)
        random.shuffle(pool)
        selected = pool[: min(num_questions, len(pool))]

        self.questions: List[Question] = []
        for q in selected:
            opts = list(enumerate(q["options"]))
            random.shuffle(opts)
            new_options = [text for _, text in opts]
            new_answer_index = [i for i, (orig_i, _) in enumerate(opts) if orig_i == q["answer_index"]][0]
            self.questions.append(Question(
                id=q["id"], question=q["question"], options=new_options,
                answer_index=new_answer_index, explanation=q.get("explanation", ""),
            ))

        self.answers: Dict[int, Optional[int]] = {i: None for i in range(len(self.questions))}
        self.time_per_question = DEFAULT_TIME_PER_QUESTION.get(difficulty, 25)
        self.question_start_times: Dict[int, float] = {}

    def total(self) -> int:
        return len(self.questions)

    def answered_count(self) -> int:
        return sum(1 for v in self.answers.values() if v is not None)

    def is_fully_answered(self) -> bool:
        return self.answered_count() == self.total()

    def score(self):
        correct = sum(
            1 for i, q in enumerate(self.questions) if q.is_correct(self.answers.get(i))
        )
        incorrect = self.total() - correct
        percentage = round((correct / self.total()) * 100, 1) if self.total() else 0
        return correct, incorrect, correct, percentage
