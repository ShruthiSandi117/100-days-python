from question_model import QuestionModel
from data import question_data
from quiz_brain import QuizBrain

questionBank = []
for que in question_data:
    questionBank.append(QuestionModel(que['question'], que['correct_answer']))


obj = QuizBrain(questionBank)
while obj.still_has_questionset():
    print(f"{obj.next_question()}\n")
print(f"You completed the quiz and your final score is {obj.score}")