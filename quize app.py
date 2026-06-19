from tkinter import *

# QUESTIONS
questions = (
    "Who is known as the father of Computer Science?",

    "What is a conceptual skill to have when solving arithmetic problems?",

    "Which analysis in problem solving involves pros and cons?",

    "Which of the following is a secondary storage device?",

    "Which of these is NOT a department in the Faculty of CIS?"
)

# OPTIONS
options = (
    ("A. Charles Babbage",
     "B. Alan Turing",
     "C. Bill Gates",
     "D. Mark Zuckerberg"),

    ("A. Critical thinking",
     "B. Singing ability",
     "C. Dancing skill",
     "D. Painting"),

    ("A. Divide and conquer",
     "B. Swot analysis",
     "C. Cost and benefits analysis",
     "D. Brute force analysis"),

    ("A. Read only memory",
     "B. Keyboard",
     "C. Random access memory",
     "D. Compact disk"),

    ("A. Computer Science",
     "B. Telecommunications Science",
     "C. Information Technology",
     "D. Computer Engineering")
)

# CORRECT ANSWERS
answers = ("B", "A", "C", "D", "D")


score = 0
question_num = 0
# STORE USER ANSWERS
user_answers = [""] * len(questions)

# FUNCTION TO LOAD NEXT QUESTION
def next_question():
    global question_num

    if question_num < len(questions):

        question_label.config(
            text=questions[question_num]
        )

        option1.config(
            text=options[question_num][0],
            value="A"
        )

        option2.config(
            text=options[question_num][1],
            value="B"
        )

        option3.config(
            text=options[question_num][2],
            value="C"
        )

        option4.config(
            text=options[question_num][3],
            value="D"
        )

        # SHOW PREVIOUSLY SELECTED ANSWER
        var.set(user_answers[question_num])

    else:
        show_result()

# FUNCTION TO CHECK ANSWER
def check_answer():
    global question_num

    # SAVE CURRENT ANSWER
    user_answers[question_num] = var.get()

    question_num += 1
    next_question()

# FUNCTION TO SHOW PREVIOUS QUESTIONS
def previous_question():
    global question_num

    # SAVE CURRENT ANSWER BEFORE MOVING
    user_answers[question_num] = var.get()

    if question_num > 0:
        question_num -= 1
        next_question()

# FUNCTION TO SHOW FINAL RESULT
def show_result():

    score = 0

    # CALCULATE SCORE AT THE END
    for i in range(len(questions)):
        if user_answers[i] == answers[i]:
            score += 1

    percentage = int(
        (score / len(questions)) * 100
    )

    if percentage >= 80:
        message = "Excellent Work!"
    elif percentage >= 50:
        message = "Good Job!"
    else:
        message = "Keep Practicing!"

    question_label.config(
        text=f"Your Score: {percentage}%\n{message}"
    )

    option1.pack_forget()
    option2.pack_forget()
    option3.pack_forget()
    option4.pack_forget()
    submit_button.pack_forget()
    previous_button.pack_forget()

# MAIN WINDOW
window = Tk()

window.title("CIS Quiz App")
window.geometry("750x550")
window.config(bg="#0A3D62")

# TITLE
title_label = Label(
    window,
    text="CS QUIZ APP (GROUP 3)",
    font=("Arial", 24, "bold"),
    bg="#0A3D62",
    fg="white"
)

title_label.pack(pady=20)

# QUESTION LABEL
question_label = Label(
    window,
    text="",
    font=("Arial", 17, "bold"),
    wraplength=650,
    bg="#0A3D62",
    fg="white"
)

question_label.pack(pady=20)

# VARIABLE
var = StringVar()

# RADIO BUTTONS
option1 = Radiobutton(
    window,
    font=("Arial", 14),
    bg="white",
    fg="#0A3D62",
    width=35,
    variable=var,
    value="A",
    selectcolor="#D6EAF8"
)

option2 = Radiobutton(
    window,
    font=("Arial", 14),
    bg="white",
    fg="#0A3D62",
    width=35,
    variable=var,
    value="B",
    selectcolor="#D6EAF8"
)

option3 = Radiobutton(
    window,
    font=("Arial", 14),
    bg="white",
    fg="#0A3D62",
    width=35,
    variable=var,
    value="C",
    selectcolor="#D6EAF8"
)

option4 = Radiobutton(
    window,
    font=("Arial", 14),
    bg="white",
    fg="#0A3D62",
    width=35,
    variable=var,
    value="D",
    selectcolor="#D6EAF8"
)

# DISPLAY OPTIONS
option1.pack(pady=5)
option2.pack(pady=5)
option3.pack(pady=5)
option4.pack(pady=5)

# BUTTON FRAME
button_frame = Frame(
    window,
    bg="#0A3D62"
)

button_frame.pack(pady=30)

# PREVIOUS BUTTON
previous_button = Button(
    button_frame,
    text="PREVIOUS",
    command=previous_question,
    font=("Arial", 14, "bold"),
    bg="white",
    fg="#0A3D62",
    width=15
)

previous_button.pack(side=LEFT, padx=10)

# NEXT BUTTON
submit_button = Button(
    button_frame,
    text="NEXT",
    command=check_answer,
    font=("Arial", 14, "bold"),
    bg="white",
    fg="#0A3D62",
    width=15
)

submit_button.pack(side=LEFT, padx=10)

# START QUIZ
next_question()

# RUN PROGRAM
window.mainloop()