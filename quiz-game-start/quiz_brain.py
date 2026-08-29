class QuizBrain:
    def __init__(self, question_list):
        self.score = 0
        self.question_number = 0
        self.question_list = question_list

    def check_answer(self, user_answer,  current_answer):
        if user_answer == current_answer:
            self.score+=1
            return (f" you are right\n The correct answer was :{current_answer}\n "
                    f"Your score is {self.score}/{self.question_number}")
        else:
            return (f" You are wrong\n The correct answer was :{current_answer}\n "
                    f"Your score is {self.score}/{self.question_number}")

    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"Q{self.question_number} : {current_question.question} [True/False]" )
        return self.check_answer(user_answer, current_question.correct_answer)

    def still_has_questionset(self):
        length = len(self.question_list)
        return self.question_number < length

