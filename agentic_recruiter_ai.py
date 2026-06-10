import nltk
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk
from tkinter import messagebox

# Download NLTK data
nltk.download('punkt')

print("AI Recruiter Program Started")

# -----------------------------
# Job Description
# -----------------------------
job_description = """
We are looking for a Python developer with knowledge of
Machine Learning, Data Structures, SQL, and Problem Solving.
"""

# -----------------------------
# Resume Path
# -----------------------------
pdf_path = r"C:\Users\pravasya\Downloads\resume.pdf"

# -----------------------------
# Read Resume PDF
# -----------------------------
try:
    reader = PyPDF2.PdfReader(pdf_path)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text

except Exception as e:
    print("Error reading PDF:", e)
    exit()

# -----------------------------
# Resume Similarity Calculation
# -----------------------------
vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform(
    [job_description, resume_text]
)

similarity_score = cosine_similarity(
    vectors[0:1],
    vectors[1:2]
)

match_score = similarity_score[0][0]

print("Resume Match Score:", round(match_score * 100, 2), "%")

# -----------------------------
# Interview Questions
# -----------------------------
questions = [
    "What is Python?",
    "Explain Machine Learning.",
    "What is Overfitting?",
    "What is SQL?",
    "Name some Python libraries used in Machine Learning.",
    "Explain Data Structures."
]

current_q = 0
interview_score = 0

# -----------------------------
# Main GUI
# -----------------------------
window = tk.Tk()
window.title("AI Recruiter Interview System")
window.geometry("700x500")
window.configure(bg="#e6f2ff")

title = tk.Label(
    window,
    text="AI Recruiter Interview",
    font=("Arial", 22, "bold"),
    bg="#e6f2ff"
)
title.pack(pady=10)

match_label = tk.Label(
    window,
    text=f"Resume Match Score: {round(match_score*100,2)}%",
    font=("Arial", 12, "bold"),
    bg="#e6f2ff",
    fg="blue"
)
match_label.pack()

progress_label = tk.Label(
    window,
    text=f"Question 1/{len(questions)}",
    font=("Arial", 12),
    bg="#e6f2ff"
)
progress_label.pack(pady=5)

question_label = tk.Label(
    window,
    text=questions[current_q],
    font=("Arial", 15),
    wraplength=600,
    bg="#e6f2ff"
)
question_label.pack(pady=20)

answer_box = tk.Text(
    window,
    height=6,
    width=70
)
answer_box.pack()

# -----------------------------
# Next Question Function
# -----------------------------
def next_question():
    global current_q
    global interview_score

    answer = answer_box.get("1.0", "end").strip()

    # Simple answer evaluation
    if len(answer.split()) >= 4:
        interview_score += 1

    answer_box.delete("1.0", "end")

    current_q += 1

    if current_q < len(questions):
        question_label.config(text=questions[current_q])
        progress_label.config(
            text=f"Question {current_q+1}/{len(questions)}"
        )

    else:
        window.destroy()
        show_result()

# -----------------------------
# Result Window
# -----------------------------
def show_result():
    result_window = tk.Tk()
    result_window.title("Recruitment Result")
    result_window.geometry("500x350")
    result_window.configure(bg="#e6ffe6")

    if match_score >= 0.30 and interview_score >= 3:
        decision = "FINAL DECISION: SELECTED ✅"
    else:
        decision = "FINAL DECISION: NOT SELECTED ❌"

    title = tk.Label(
        result_window,
        text="Recruitment Result",
        font=("Arial", 20, "bold"),
        bg="#e6ffe6"
    )
    title.pack(pady=20)

    score_label = tk.Label(
        result_window,
        text=f"Resume Match Score: {round(match_score*100,2)}%",
        font=("Arial", 14),
        bg="#e6ffe6"
    )
    score_label.pack(pady=10)

    interview_label = tk.Label(
        result_window,
        text=f"Interview Score: {interview_score}/{len(questions)}",
        font=("Arial", 14),
        bg="#e6ffe6"
    )
    interview_label.pack(pady=10)

    result_label = tk.Label(
        result_window,
        text=decision,
        font=("Arial", 18, "bold"),
        bg="#e6ffe6"
    )
    result_label.pack(pady=25)

    result_window.mainloop()

# -----------------------------
# Next Button
# -----------------------------
next_button = tk.Button(
    window,
    text="Next Question",
    command=next_question,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=20
)

next_button.pack(pady=20)

# -----------------------------
# Start GUI
# -----------------------------
window.mainloop()