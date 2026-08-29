from six import text_type

from data import question_data
class QuestionModel:
    def __init__(self, question, correct_answer):
        self.question = question
        self.correct_answer = correct_answer

    def display(self):
        return f"{self.question}: {self.correct_answer}"

