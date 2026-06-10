import tkinter as tk
from tkinter import messagebox
import random

# ------------------ QUESTIONS ------------------
quiz = [
    {
        "question": "Capital of India?",
        "options": ["Mumbai", "Delhi", "Chennai", "Kolkata"],
        "answer": "Delhi"
    },
    {
        "question": "5 * 6 = ?",
        "options": ["11", "30", "25", "20"],
        "answer": "30"
    },
    {
        "question": "Python is?",
        "options": ["Snake", "Language", "Game", "OS"],
        "answer": "Language"
    },
    {
        "question": "Which is a programming language?",
        "options": ["HTML", "CSS", "Python", "Photoshop"],
        "answer": "Python"
    }
]

random.shuffle(quiz)

# ------------------ VARIABLES ------------------
q_index = 0
score = 0
time_left = 10
timer_id = None

# ------------------ WINDOW ------------------
root = tk.Tk()
root.title("Quiz App")
root.geometry("400x350")

# ------------------ UI ------------------
question_label = tk.Label(root, text="", wraplength=350, font=("Arial", 14))
question_label.pack(pady=20)

timer_label = tk.Label(root, text="Time: 10", font=("Arial", 12))
timer_label.pack()

buttons = []
for i in range(4):
    btn = tk.Button(root, text="", width=25, height=2)
    btn.pack(pady=5)
    buttons.append(btn)

# ------------------ FUNCTIONS ------------------

def load_question():
    global time_left

    if q_index < len(quiz):
        time_left = 10
        q = quiz[q_index]

        question_label.config(text=f"Q{q_index+1}: {q['question']}")

        for i in range(4):
            buttons[i].config(
                text=q["options"][i],
                bg="SystemButtonFace",
                command=lambda opt=q["options"][i]: check_answer(opt)
            )

        countdown()
    else:
        show_result()


def check_answer(selected):
    global score

    correct = quiz[q_index]["answer"]

    # Highlight answer
    for btn in buttons:
        if btn["text"] == correct:
            btn.config(bg="green")
        elif btn["text"] == selected:
            btn.config(bg="red")

    if selected == correct:
        score += 1

    root.after(1000, next_question)


def next_question():
    global q_index
    q_index += 1
    load_question()


def countdown():
    global time_left, timer_id

    timer_label.config(text=f"Time: {time_left}")

    if time_left > 0:
        time_left -= 1
        timer_id = root.after(1000, countdown)
    else:
        next_question()


def show_result():
    percentage = (score / len(quiz)) * 100

    message = f"Score: {score}/{len(quiz)}\nPercentage: {percentage:.2f}%\n"

    if percentage >= 80:
        message += "Excellent!"
    elif percentage >= 50:
        message += "Good job!"
    else:
        message += "Keep practicing!"

    messagebox.showinfo("Quiz Result", message)
    root.quit()


# ------------------ START ------------------
load_question()
root.mainloop()
