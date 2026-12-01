import random

questions = {
    "What is the capital of Japan?": "tokyo",
    "Which planet is known as the Red Planet?": "mars",
    "What is the chemical symbol for gold?": "au",
    "What is the largest ocean on Earth?": "pacific",
    "Which gas do humans need to breathe to survive?": "oxygen",
    "What is the hardest natural substance on Earth?": "diamond",
    "Which animal is known as the Ship of the Desert?": "camel",
    "What is the fastest land animal?": "cheetah",
    "Which sport is played using a shuttlecock?": "badminton",
    "Which metal is liquid at room temperature?": "mercury",
    "Which continent is the Sahara Desert located in?": "africa",
    "What is the official language of Brazil?": "portuguese",
    "Which planet is famous for its prominent rings?": "saturn",
    "Which organ pumps blood through the human body?": "heart",
    "What is the currency of India?": "rupee"
}

def python_trivia_game():
    
    questions_list = list(questions.keys())   # All of the keys of the questions
    total_question = 6   # It will the ask the question randomly 6 times
    score = 0    # Stores the score the for total correct answer 1 correct answer = 1
    
    selected_questions = random.sample(questions_list, total_question)  # It select random question total 6 questions and give the list or a number to the question
    
    for idx, question in enumerate(selected_questions):  # it will assign the index and value, ex- a for 0 and b for 1
        print(f"{idx + 1}. {question}")   # It prints the question and assign idx start with 1 not 0 and question 

        user_answer = input("Your Answer: ").lower().strip()  # User typing answer and converting lower case and remore any space
        correct_answer = questions[question]  # Check the correct answer
        
        if user_answer == correct_answer.lower():   
            print("Correct!\n")
            score += 1   # Give the score 1 for correct answer
            
        else:
            print(f"Wrong. The correct answer is: {correct_answer}.\n")  # Print the correct answer when user inter wrong answer
        

    print(f"Game Over! Your final score is: {score}/{total_question}")  # Pritn the total score out of total question


python_trivia_game()     # Runs the Game!