import tkinter as tk
from tkinter import messagebox

# Quiz Data
quiz_data = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Delhi", "Chennai", "Kolkata"],
        "answer": "Delhi"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["Python", "Java", "JavaScript", "C++"],
        "answer": "JavaScript"
    },
    {
        "question": "Who developed Python?",
        "options": ["Dennis Ritchie", "Guido van Rossum", "James Gosling", "Bjarne Stroustrup"],
        "answer": "Guido van Rossum"
    },
    {
        "question": "What is 5 + 3?",
        "options": ["6", "7", "8", "9"],
        "answer": "8"
    }
]

# Variables
current_q = 0
score = 0

# Window
root = tk.Tk()
root.title("Quiz App")
root.geometry("400x300")
root.config(bg="white")

# Question Label
question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=350, bg="white")
question_label.pack(pady=20)

# Selected option variable
selected_option = tk.StringVar()

# Radio buttons
radio_buttons = []
for i in range(4):
    rb = tk.Radiobutton(root, text="", variable=selected_option,
                        font=("Arial", 12), bg="white", anchor="w")
    rb.pack(fill="x", padx=20, pady=2)
    radio_buttons.append(rb)

# Load Question
def load_question():
    question_label.config(text=quiz_data[current_q]["question"])
    selected_option.set(None)

    for i, option in enumerate(quiz_data[current_q]["options"]):
        radio_buttons[i].config(text=option, value=option)

# Next Button Function
def next_question():
    global current_q, score

    selected = selected_option.get()

    if selected == "":
        messagebox.showwarning("Warning", "Please select an option!")
        return

    if selected == quiz_data[current_q]["answer"]:
        score += 1

    current_q += 1

    if current_q < len(quiz_data):
        load_question()
    else:
        show_result()

# Show Result
def show_result():
    messagebox.showinfo("Result", f"Your Score: {score}/{len(quiz_data)}")
    root.quit()

# Next Button
next_btn = tk.Button(root, text="Next", command=next_question,
                     bg="#007BFF", fg="white", font=("Arial", 12))
next_btn.pack(pady=20)

# Start Quiz
load_question()

root.mainloop()
