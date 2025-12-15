from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"

class QuizUI:
    def __init__(self,quiz:QuizBrain):
        self.score = 0

        self.quiz = quiz

        self.window = Tk()
        self.window.title("TRIVIA")
        self.window.config(bg=THEME_COLOR,padx=20,pady=20)

        self.label = Label(text=f"Score:{self.score}",bg=THEME_COLOR,fg="white")
        self.label.grid(row=0,column=1)

        yes_img = PhotoImage(file="./images/true.png")
        self.yes = Button(image=yes_img,highlightthickness=0,command=self.yes_pressed)
        self.yes.grid(row=2,column=0)

        no_img = PhotoImage(file="images/false.png")
        self.no = Button(image=no_img,highlightthickness=0,command=self.no_pressed)
        self.no.grid(row=2, column=1)

        self.canvas = Canvas(height=250,width=300)
        self.question_text = self.canvas.create_text(150,125,width=280,text="BHIIH",fill=THEME_COLOR,font=("Times New Roman",20,"italic"))
        self.canvas.grid(row=1,column=0,columnspan=2,pady=50)

        self.get_next_question()

        self.window.mainloop()

    def get_next_question(self):
        self.canvas.configure(bg="white")
        if self.quiz.still_has_questions():
            next_question_text = self.quiz.next_question()
            self.canvas.itemconfigure(self.question_text,text=next_question_text)
        else:
            self.canvas.itemconfigure(self.question_text,text=f"COMPLETED QUIZ\nSCORE:{self.score}/10")
            self.yes.config(state="disabled")
            self.no.config(state="disabled")

    def yes_pressed(self):
        is_right = self.quiz.check_answer("True")
        self.give_feedback(is_right)

    def no_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)

    def give_feedback(self,is_right):
        if is_right:
            self.score += 1
            self.canvas.configure(bg="light green")
            self.label.config(text=f"Score:{self.score}")
        else:
            self.canvas.configure(bg="red")
        self.window.after(1000,self.get_next_question)

