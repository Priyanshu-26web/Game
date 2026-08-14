print("***************")
print("Welcome to Quiz Game!!!!")

question_bank=[
    "How many planets are there?",
    "Which planet is nearest to sun?",
    "Which is the largest planet?",
    "Who discoverd gravity?",
    "Which country has the most population?",
]
options = (
    ('A.1','B.3','C.4','D.8'),
    ('A.Earth','B.Venus','C.Mercury','D.Uranus'),
    ('A.Earth','B.Jupiter','C.Mars','D.Saturn'),
    ('A.Einstein','B.Newton','C.Edison','D.Gauss'),
    ('A.India','B.China','C.Japan','D.Russia'),
)
answer = ('D','C','B','B','A')
question_num = 0
score = 0
for question in question_bank:
    print("___________________________")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Enter A,B,C,D: ").upper()
    if guess == answer[question_num]:
        print("CORRECT")
        score += 20
    else:
        print("INCORRECT") 
        score -= 10
    question_num += 1
    if question_num < len(answer) -1:
        input("Hit enter for next question")
input("Enter to get your answer")
print('Your score is ',score)