# CODELAB ASSESSMENT - Exercise 1 
# By Hanz Athane Iñigo G. Muñoz / Cyber Security Y2 G1
# Tutor - Sir Febin

# !!! BEFORE EVERYTHING !!!
# !!! The user must run this command in command prompt or vscode terminal first and install: pip install pillow

import random, winsound
import tkinter as tk
from tkinter import *
from random import randint, choice
from PIL import Image, ImageTk

# the main variables
root = tk.Tk()
root.title("Math Quiz")
root.geometry("1080x720")
root.resizable(False, False)
picture = Image.open("Assessment 1 - Skills Portfolio/A1 - Resources/starry_background.png")
picture = picture.resize((1080, 720))
background_image = ImageTk.PhotoImage(picture)
MUSIC = "Assessment 1 - Skills Portfolio/A1 - Resources/pixel-worlds-ost.wav"
music_on = True
musicbuttons = []

#these variables are shared by all 3 difficulties
# string/intvar are tkinter variables that are linked to widgets
question= tk.StringVar() # keeps track of the current question
answer = tk.StringVar() # this keeps track of the correct answer to the question
givenAnswer = tk.StringVar() # givenAnswer is the info typed into the entrybox
score = tk.IntVar() # keeps track of the user's socre
questionNumber = tk.IntVar() # identifies which number the user is on
attempts = 0 # the number of attempts

# this function allows the frames to be switched between eachother, this function brings the frame getting called so it displays the frame to the user
def showframe(frame):
    tk.Misc.tkraise(frame)

# the function to load all the different backgrounds for each difficulty
def background(path):
    img = Image.open(path).resize((1080, 720))
    return ImageTk.PhotoImage(img)
easy_bg = background("Assessment 1 - Skills Portfolio/A1 - Resources/City_Orb1.webp")
moderate_bg = background("Assessment 1 - Skills Portfolio/A1 - Resources/Star_Orb1.webp")
advanced_bg = background("Assessment 1 - Skills Portfolio/A1 - Resources/Alien_Orb1.webp")

_RealLabel = tk.Label

class CanvasLabel: # draws transparent text into a canvas
    def __init__(self, canvas, text="", font=("Fixedsys", 20), fg="white", **kwargs):
        if fg.lower() == "black":  # sets black to white on some unreadable backgrounds 
            fg = "white"
        self.canvas, self.text, self.font, self.fg, self.id = canvas, text, font, fg, None # saves the settings

    def place(self, relx=0, rely=0, anchor="center", **kwargs): # draws the text and converts the relx/y into 1080x720 for the window
        self.id = self.canvas.create_text(relx * 1080, rely * 720, text=self.text, font=self.font, fill=self.fg, anchor=anchor, justify="center")

    def config(self, text=None, fg=None, **kwargs): # changes the text color (and black is still turned into white)
        if text is not None: self.text = text
        if fg is not None: self.fg = "white" if fg.lower() == "black" else fg
        self.canvas.itemconfig(self.id, text=self.text, fill=self.fg)
 
    def destroy(self): # removes the text
        self.canvas.delete(self.id)

def _label(master, **kwargs): # canvas is turned into transparent text, and anything else is turned into a normal label
    if isinstance(master, tk.Canvas):
        return CanvasLabel(master, **kwargs)
    return _RealLabel(master, **kwargs)

tk.Label = _label # every tk.Label utilizes this specific command

# every single function is responsible for generating and resetting the question itself, it is also responible for managing/running when a button is clicked  
def starteasy():
    questionNumber.set(0)
    generateQuestion()
    showframe(easy)
    score.set(0)

def startmoderate():
    questionNumber.set(0)
    generateQuestion2()
    showframe(moderate)
    score.set(0)

def startadvanced():
    questionNumber.set(0)
    generateQuestion3()
    showframe(advanced)
    score.set(0)

# this allows the questions to be generated through numbers 1-9 so the questions are randomized between those numbers
def generateQuestion():
    global questionlabel, attempts # global controls other items outside of the function 
    attempts = 0
    questionNumber.set(questionNumber.get() + 1) # this allows it to move onto the next question number
    number1 = random.randint(1, 9) # randomly generates the first number of the question
    number2= random.randint(1, 9) # randomly generates the second number of the question
    operator = random.choice(['+', '-']) # picks addition and subtraction, * and / are not included due to them being too hard
    question.set(str(number1) + operator + str(number2)) # this is responsible for combining the two numbers along with the sign
    answer.set(eval(question.get()))
    if questionlabel:
        questionlabel.destroy()
    questionlabel = tk.Label(easy, text=f"Question : {question.get()}", font=("Fixedsys", 20))
    questionlabel.place(relx=0.5, rely=0.3, anchor="center")

# this function is respnsible for checking the user input, updating the score and checking the answer. This is also responsible for going to the next question
def checkAnswer():
    global scorelabel, attempts, restartbutton, backbutton
    if questionNumber.get() > 10 : # limits the questions to 10 questions only
        return
    global resultlabel
    if resultlabel:
        resultlabel.destroy()

# this compares the question to the correct answer
    if str(answer.get()) == givenAnswer.get():
        if attempts == 0:
            score.set(score.get() + 10)
        else:
            score.set(score.get() + 5) # points system, awarding 10 points for the first try and 5 for the second try
        resultlabel = tk.Label(easy, text="Correct", font=("Fixedsys", 20), fg="green")
        resultlabel.place(relx=0.5, rely=0.6, anchor="center")
        scorelabel.destroy()
        scorelabel = tk.Label(easy, text=f"Score : {score.get()}", font=("Fixedsys", 20), fg="black")
        scorelabel.place(relx=0.5, rely=0.7, anchor="center")
    else:
        if attempts == 0: # this enables the user to have a second chance at answering the question
            attempts = 1
            givenAnswer.set("")
            resultlabel = tk.Label(easy, text="WRONG! try again", font=("Fixedsys", 20), fg="red") # 2nd chance
            resultlabel.place(relx=0.5, rely=0.6, anchor="center")
            return
        resultlabel = tk.Label(easy, text="WRONG!", font=("Fixedsys", 20), fg="red") # completely wrong answer, the question moves onto the next and awards 0 points
        resultlabel.place(relx=0.5, rely=0.6, anchor="center")
    givenAnswer.set("")
    if questionNumber.get() == 10: # limits the questions to 10, and shows the user's final score along with a back button and a restart button
        if score.get() >= 50:
            menu.itemconfig(badge_easy, state="normal")
        scorelabel.destroy()
        scorelabel = tk.Label(easy, text=f"Final score: {score.get()}\n {rankings(score.get())}", font=("Fixedsys", 20), fg="black")
        scorelabel.place(relx=0.5, rely=0.65, anchor="center")
        restartbutton = tk.Button(easy, text="Restart?", font=("Fixedsys", 20), fg="#5f91db", bg="#040825", command=Restart)
        restartbutton.place(relx=0.5, rely=0.8, anchor="center")
        backbutton = tk.Button(easy, text="Back", font=("Fixedsys", 20,), fg="#5f91db", bg="#040825", command=Back)
        backbutton.place(relx=0.5, rely=0.9, anchor="center")
        questionNumber.set(11) # 11 means the questions are finished
        resultlabel.destroy()
    else: generateQuestion() # if its not 11, generate more questions to be answered

# This function runs when the restart button is clicked, and resets everything to be answered again
def Restart():
    global scorelabel, resultlabel, restartbutton
    scorelabel.destroy()
    resultlabel.config(text="Result", fg="black")
    score.set(0)
    questionNumber.set(0)
    givenAnswer.set("")
    generateQuestion() # makes the question again, to be answered a second time
    scorelabel = tk.Label(easy, text=f"Score: {score.get()}", font=("Fixedsys", 20), fg="black")
    scorelabel.place(relx=0.5, rely=0.7, anchor="center")
    restartbutton.destroy()
    backbutton.destroy() # all the .destroy() commands are to reset everything, such as scorelabel, restartbutton, and backbutton
    
def Back(): # this function depends on the restart function to run along with showing the main menu frame, basically doing the same purpose as the restart but taking you back to the menu
    Restart()
    showframe(menu)

#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER

# everything from this point onwards are basically the same function utilized in the easy difficulty, please refer to those explanations for information, thanks :)


#please refer to easy difficulty's functions :)
def generateQuestion2():
    global questionlabel2, attempts
    attempts = 0
    questionNumber.set(questionNumber.get() + 1)
    number1 = random.randint(10, 99)
    number2= random.randint(10, 99)
    operator = random.choice(['+', '-'])
    question.set(str(number1) + operator + str(number2))
    answer.set(eval(question.get()))
    if questionlabel2:
        questionlabel2.destroy()
    questionlabel2 = tk.Label(moderate, text=f"Question : {question.get()}", font=("Fixedsys", 20))
    questionlabel2.place(relx=0.5, rely=0.3, anchor="center")

#please refer to easy difficulty's functions :)
def checkAnswer2():
    global scorelabel2, attempts, restartbutton2, backbutton
    if questionNumber.get() > 10 :
        return
    global resultlabel2
    if resultlabel2:
        resultlabel2.destroy()

    if str(answer.get()) == givenAnswer.get():
        if attempts == 0:
            score.set(score.get() + 10)
        else:
            score.set(score.get() + 5)
        resultlabel2 = tk.Label(moderate, text="Correct", font=("Fixedsys", 20), fg="green")
        resultlabel2.place(relx=0.5, rely=0.6, anchor="center")
        scorelabel2.destroy()
        scorelabel2 = tk.Label(moderate, text=f"Score : {score.get()}", font=("Fixedsys", 20), fg="black")
        scorelabel2.place(relx=0.5, rely=0.7, anchor="center")
    else:
        if attempts == 0:
            attempts = 1
            givenAnswer.set("")
            resultlabel2 = tk.Label(moderate, text="WRONG! try again", font=("Fixedsys", 20), fg="red")
            resultlabel2.place(relx=0.5, rely=0.6, anchor="center")
            return
        resultlabel2 = tk.Label(moderate, text="WRONG!", font=("Fixedsys", 20), fg="red")
        resultlabel2.place(relx=0.5, rely=0.6, anchor="center")
    givenAnswer.set("")
    if questionNumber.get() == 10:
        if score.get() >= 50:
            menu.itemconfig(badge_moderate, state="normal")
        scorelabel2.destroy()
        scorelabel2 = tk.Label(moderate, text=f"Final score: {score.get()}\n {rankings(score.get())}", font=("Fixedsys", 20), fg="black")
        scorelabel2.place(relx=0.5, rely=0.65, anchor="center")
        restartbutton2 = tk.Button(moderate, text="Restart?", font=("Fixedsys", 20), fg="#5f91db", bg="#040825", command=Restart2)
        restartbutton2.place(relx=0.5, rely=0.8, anchor="center")
        backbutton = tk.Button(moderate, text="Back", font=("Fixedsys", 20,), fg="#5f91db", bg="#040825", command=Back2)
        backbutton.place(relx=0.5, rely=0.9, anchor="center")
        questionNumber.set(11)
        resultlabel2.destroy()
    else: generateQuestion2()

#please refer to easy difficulty's functions :)
def Restart2():
    global scorelabel2, resultlabel2, restartbutton2
    scorelabel2.destroy()
    resultlabel2.config(text="Result", fg="black")
    score.set(0)
    questionNumber.set(0)
    givenAnswer.set("")
    generateQuestion2()
    scorelabel2 = tk.Label(moderate, text=f"Score: {score.get()}", font=("Fixedsys", 20), fg="black")
    scorelabel2.place(relx=0.5, rely=0.7, anchor="center")
    restartbutton2.destroy()
    backbutton.destroy()

#please refer to easy difficulty's functions :)
def Back2():
    Restart2()
    showframe(menu)

#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER#BORDER

#please refer to easy difficulty's functions :)
def generateQuestion3():
    global questionlabel3, attempts
    attempts = 0
    questionNumber.set(questionNumber.get() + 1)
    number1 = random.randint(1000, 9999)
    number2= random.randint(1000, 9999)
    operator = random.choice(['+', '-'])
    question.set(str(number1) + operator + str(number2))
    answer.set(eval(question.get()))
    if questionlabel3:
        questionlabel3.destroy()
    questionlabel3 = tk.Label(advanced, text=f"Question : {question.get()}", font=("Fixedsys", 20))
    questionlabel3.place(relx=0.5, rely=0.3, anchor="center")

#please refer to easy difficulty's functions :)
def checkAnswer3():
    global scorelabel3, attempts, restartbutton3, backbutton
    if questionNumber.get() > 10 :
        return
    global resultlabel3
    if resultlabel3:
        resultlabel3.destroy()

    if str(answer.get()) == givenAnswer.get():
        if attempts == 0:
            score.set(score.get() + 10)
        else:
            score.set(score.get() + 5)
        resultlabel3 = tk.Label(advanced, text="Correct", font=("Fixedsys", 20), fg="green")
        resultlabel3.place(relx=0.5, rely=0.6, anchor="center")
        scorelabel3.destroy()
        scorelabel3 = tk.Label(advanced, text=f"Score : {score.get()}", font=("Fixedsys", 20), fg="black")
        scorelabel3.place(relx=0.5, rely=0.7, anchor="center")
    else:
        if attempts == 0:
            attempts = 1
            givenAnswer.set("")
            resultlabel3 = tk.Label(advanced, text="WRONG! try again", font=("Fixedsys", 20), fg="red")
            resultlabel3.place(relx=0.5, rely=0.6, anchor="center")
            return
        resultlabel3 = tk.Label(advanced, text="WRONG!", font=("Fixedsys", 20), fg="red")
        resultlabel3.place(relx=0.5, rely=0.6, anchor="center")
    givenAnswer.set("")
    if questionNumber.get() == 10:
        if score.get() >= 50:
            menu.itemconfig(badge_advanced, state="normal")
        scorelabel3.destroy()
        scorelabel3 = tk.Label(advanced, text=f"Final score: {score.get()}\n {rankings(score.get())}", font=("Fixedsys", 20), fg="black")
        scorelabel3.place(relx=0.5, rely=0.65, anchor="center")
        restartbutton3 = tk.Button(advanced, text="Restart?", font=("Fixedsys", 20), fg="#5f91db", bg="#040825", command=Restart3)
        restartbutton3.place(relx=0.5, rely=0.8, anchor="center")
        backbutton = tk.Button(advanced, text="Back", font=("Fixedsys", 20,), fg="#5f91db", bg="#040825", command=Back3)
        backbutton.place(relx=0.5, rely=0.9, anchor="center")
        questionNumber.set(11)
        resultlabel3.destroy()
    else: generateQuestion3()

#please refer to easy difficulty's functions :)
def Restart3():
    global scorelabel3, resultlabel3
    scorelabel3.destroy()
    resultlabel3.config(text="Result", fg="black")
    score.set(0)
    questionNumber.set(0)
    givenAnswer.set("")
    generateQuestion3()
    scorelabel3 = tk.Label(advanced, text=f"Score: {score.get()}", font=("Fixedsys", 20), fg="black")
    scorelabel3.place(relx=0.5, rely=0.7, anchor="center")
    restartbutton3.destroy()
    backbutton.destroy()

#please refer to easy difficulty's functions :)
def Back3():
    Restart3()
    showframe(menu)

# takes the final score of the user and gives a rank based on the score, each with varying ranks
def rankings(finalscore):
    if finalscore == 100:
        return "Rank S (AMAZING WORK!)"
    elif finalscore >= 70:
        return "Rank A (Good job!)"
    elif finalscore >=50:
        return "Rank B (Not bad!)"
    elif finalscore >=40:
        return "Rank C (You could do better!)"
    else:
        return "Rank F (How do you even manage that?!)"

def playmusic():
    winsound.PlaySound(MUSIC, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)

def musictoggle(): # the function for toggling the music ON/OFF
    global music_on
    if music_on:
        winsound.PlaySound(None, winsound.SND_PURGE) # stops the music
        music_on = False
    else:
        playmusic() #starts the music
        music_on = True
    for b in musicbuttons:
            b.config(text="Mute Music" if music_on else "Play Music")

def badges(path, size=(100, 100)):
    img = Image.open(path).resize(size)
    return ImageTk.PhotoImage(img)
easy_badge = badges("Assessment 1 - Skills Portfolio/A1 - Resources/Bronze_Goblet.webp")
moderate_badge = badges("Assessment 1 - Skills Portfolio/A1 - Resources/Silver_Goblet.webp")
advanced_badge = badges("Assessment 1 - Skills Portfolio/A1 - Resources/Gold_Goblet.webp")


#USER INTERFACE

# simple main menu, with the title and a welcome message
menu = tk.Canvas(root, width=1080, height=720, bd=0, highlightthickness=0) # canvas is used instead of frame to make text easier to work with, in this case giving them a transparent effect
menu.create_image(0, 0, image=background_image, anchor="nw")
menu.create_text(540, 150, text="Space Traveller's Math Quiz", font=("Fixedsys", 24), fill="white")
menu.create_text(540, 200, text="Welcome to the Infamous Math Quiz!\n Care to test your knowledge?", font=("Fixedsys", 16), fill="white", justify="center")
menu.create_text(540, 350, text="Please Select the Difficulty Level:", font=("Fixedsys", 17), fill="white")
# buttons to direct to the different difficulties, each running a certain command based on the difficulty
easybutton = tk.Button(menu, text="Easy", font=("Fixedsys", 20,), fg="#30cf36", bg="#040825", command=starteasy)
easybutton.place(relx=0.25, rely=0.6, anchor="center")
moderatebutton = tk.Button(menu, text="Moderate", font=("Fixedsys", 20,), fg="#e5df1a", bg="#040825", command=startmoderate)
moderatebutton.place(relx=0.5, rely=0.6, anchor="center")
advancedbutton = tk.Button(menu, text="Advanced", font=("Fixedsys", 20,), fg="#eb1428", bg="#040825", command=startadvanced)
advancedbutton.place(relx=0.75, rely=0.6, anchor="center")
badge_easy = menu.create_image(747, 620, image=easy_badge, state="hidden")
badge_moderate = menu.create_image(867, 620, image=moderate_badge, state="hidden")
badge_advanced = menu.create_image(991, 620, image=advanced_badge, state="hidden")
menu.place(x=0, y=0)

#easy frame, includes the heading, question itself, an entrybox, a submit button, results, and a score button
easy = tk.Canvas(root, width=1080, height=720, bd=0, highlightthickness=0) # canvas is used to make the text transparent 
easy.create_image(0, 0, image=easy_bg, anchor="nw")
headinglabel = tk.Label(easy, text="Easy Level", font=("Fixedsys", 25), fg="#30cf36")
headinglabel.place(relx=0.5, rely=0.2, anchor="center")
questionlabel = tk.Label(easy, text=question.get(), font=("Fixedsys", 25), fg="Black")
questionlabel.place(relx=0.5, rely=0.3, anchor="center")
answerEntry = tk.Entry(easy, textvariable=givenAnswer, font=("Fixedsys", 25), width=25)
answerEntry.place(relx=0.5, rely=0.4, anchor="center")
submitButton = tk.Button(easy, text="SUBMIT", fg="#6ebeff", bg="#040825", font=("Fixedsys", 15), width=25, command=checkAnswer)
submitButton.place(relx=0.5, rely=0.5, anchor="center")
resultlabel = tk.Label(easy, text="Result", font=("Fixedsys", 20), fg="black")
resultlabel.place(relx=0.5, rely=0.6, anchor="center")
scorelabel = tk.Label(easy, text=f"Score : {score.get()}", font=("Fixedsys", 20), fg="black")
scorelabel.place(relx=0.5, rely=0.7, anchor="center")
easy.place(x=0, y=0)

#moderate frame, includes the heading, question itself, an entrybox, a submit button, results, and a score button
moderate = tk.Canvas(root, width=1080, height=720, bd=0, highlightthickness=0) # canvas is used to make the text transparent 
moderate.create_image(0, 0, image=moderate_bg, anchor="nw")
headinglabel = tk.Label(moderate, text="Moderate Level", font=("Fixedsys", 25), fg="#e5df1a")
headinglabel.place(relx=0.5, rely=0.2, anchor="center")
questionlabel2 = tk.Label(moderate, text=question.get(), font=("Fixedsys", 25), fg="Black")
questionlabel2.place(relx=0.5, rely=0.3, anchor="center")
answerEntry = tk.Entry(moderate, textvariable=givenAnswer, font=("Fixedsys", 25), width=25)
answerEntry.place(relx=0.5, rely=0.4, anchor="center")
submitButton = tk.Button(moderate, text="SUBMIT", fg="#6ebeff", bg="#040825", font=("Fixedsys", 15), width=25, command=checkAnswer2)
submitButton.place(relx=0.5, rely=0.5, anchor="center")
resultlabel2 = tk.Label(moderate, text="Result", font=("Fixedsys", 20), fg="black")
resultlabel2.place(relx=0.5, rely=0.6, anchor="center")
scorelabel2 = tk.Label(moderate, text=f"Score : {score.get()}", font=("Fixedsys", 20), fg="black")
scorelabel2.place(relx=0.5, rely=0.7, anchor="center")
moderate.place(x=0, y=0)

#advanced frame, includes the heading, question itself, an entrybox, a submit button, results, and a score button
advanced = tk.Canvas(root, width=1080, height=720, bd=0, highlightthickness=0) # canvas is used to make the text transparent 
advanced.create_image(0, 0, image=advanced_bg, anchor="nw")
headinglabel = tk.Label(advanced, text="Advanced Level", font=("Fixedsys", 25), fg="#eb1428")
headinglabel.place(relx=0.5, rely=0.2, anchor="center")
questionlabel3 = tk.Label(advanced, text=question.get(), font=("Fixedsys", 25), fg="Black")
questionlabel3.place(relx=0.5, rely=0.3, anchor="center")
answerEntry = tk.Entry(advanced, textvariable=givenAnswer, font=("Fixedsys", 25), width=25)
answerEntry.place(relx=0.5, rely=0.4, anchor="center")
submitButton = tk.Button(advanced, text="SUBMIT", fg="#6ebeff", bg="#040825", font=("Fixedsys", 15), width=25, command=checkAnswer3)
submitButton.place(relx=0.5, rely=0.5, anchor="center")
resultlabel3 = tk.Label(advanced, text="Result", font=("Fixedsys", 20), fg="black")
resultlabel3.place(relx=0.5, rely=0.6, anchor="center")
scorelabel3 = tk.Label(advanced, text=f"Score : {score.get()}", font=("Fixedsys", 20), fg="black")
scorelabel3.place(relx=0.5, rely=0.7, anchor="center")
advanced.place(x=0, y=0)

for frame in (menu, easy, moderate, advanced):
    b = tk.Button(frame, text="Mute Music", font=("Fixedsys", 12), fg="#5f91db", bg="#040825", command=musictoggle)
    b.place(relx=0.97, rely=0.03, anchor="ne")
    musicbuttons.append(b)

playmusic() # this starts the music when the program/software opens

tk.Misc.tkraise(menu) # <- this allows the menu to be the first frame that the program is showing
root.mainloop() # absolute necessity, keeps the window open

# thank you for your time :)