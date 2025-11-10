class Question:
    def __init__(self,prompt,answer):
        self.prompt=prompt
        self.answer = answer
class Quiz:
    def __init__(self,questions):
        self.questions = questions
        self.score = 0
        
    def run(self):
        for q in self.questions:
            ans = input(q.prompt + '')
            if ans.lower()== q.answer.lower():
                self.score +=1
                print(f'Your score: {self.score}/{len(self.questions)}')
    
questions =[
    Question('Capital of France ? ', 'Parise'),
    Question('5 + 5 = ? ', '10')
]

quiz = Quiz(questions)
quiz.run()         
                
       