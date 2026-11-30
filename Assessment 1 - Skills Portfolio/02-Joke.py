# CODELAB ASSESSMENT - Exercise 2
# By Hanz Athane Iñigo G. Muñoz / Cyber Security Y2 G1
# Tutor - Sir Febin

# !!! BEFORE EVERYTHING !!!
# !!! The user must run this command in command prompt or vscode terminal first and install: pip install pillow

import random, winsound
import tkinter as tk
from PIL import Image, ImageTk

# the main variables
root = tk.Tk()
root.title("jokes!")
root.geometry("1080x720")
root.resizable(False, False)
lion_img = Image.open("Assessment 1 - Skills Portfolio/A1 - Resources/alex-madagascar.png").resize((750, 750))
lion_photo = ImageTk.PhotoImage(lion_img)
speech_img = Image.open("Assessment 1 - Skills Portfolio/A1 - Resources/comicspeech.png").resize((750, 500))
speech_photo = ImageTk.PhotoImage(speech_img)
roar_sound = "Assessment 1 - Skills Portfolio/A1 - Resources/roar.wav"

MUSIC = "Assessment 1 - Skills Portfolio/A1 - Resources/madagascar_music.wav"
music_on = True
musicbuttons = []

# this function allows the frames to be switched between eachother, this function brings the frame getting called so it displays the frame to the user
def showframe(frame):
    tk.Misc.tkraise(frame)

# this function is responsible for analyzing the data in the .txt file or "reading" it
with open("randomJokes.txt", "r", encoding="utf-8") as file: # reads the file
    joke = [line for line in file.readlines() if "?" in line] # loops through each line and only keeps ones with "?", and each kept line is one joke w/ the question and punchline in the same line
    punchline_text="" # stores the punchline of the text in screen, starting empty to make room for a joke

# this function runs when the displayjoke button is clicked 
def jokeGenerator():
    if punchline_text == "": # only displays when a joke is NOT shown, so clicking the button again doesnt replace the joke 
        nextjoke()

# picks a random joke and shows the joke and punchline to show for the other functions
def nextjoke():
    global punchline_text # global lets the function configure the text outside of it
    line1, line2 = random.choice(joke).split("?", 1) # picks one joke line then splits it, line 1= is the joke, and line2 is the punchlibe
    jokelabel.config(text=line1 + "?") # shows the joke
    punchline_text = line2.strip() # saves the punchline
    punchlinelabel.config(text="") # hides the punchline until the user wills it 
    nextbutton.place_forget() #"next joke" button
    displaypunchline.place(x=860, y=521, width=270, height=58, anchor="center") # the punchline appears after the joke is told

# this function clears and resets everything when no joke was displayed
def dependancybutton():
    global punchline_text
    punchline_text="" 
    jokelabel.config(text="") # clears the joke
    punchlinelabel.config(text="") # clears the punchline
    displaypunchline.place_forget() # hides the punchline button
    nextbutton.place_forget() # hides the next joke button

# this function runs when the show punchline button is clicked, showing the punchline
def showJoke():
    punchlinelabel.config(text=punchline_text)
    if punchline_text != "": #will only show if a joke is on screen
        winsound.PlaySound(roar_sound, winsound.SND_FILENAME | winsound.SND_ASYNC)
        nextbutton.place(x=860, y=630, width=270, height=58, anchor="center")

# quits the program
def quit():
    root.destroy()

# clears the joke and redirects the user back to the main menu
def back():
    goback()
    dependancybutton()
    showframe(mainmenu)

# loads all the background for the frames
def background(path):
    img = Image.open(path).resize((1080, 720))
    return ImageTk.PhotoImage(img)
circusbg = background("Assessment 1 - Skills Portfolio/A1 - Resources/circus.jpg")
beachbg = background("Assessment 1 - Skills Portfolio/A1 - Resources/beach.jpg")

_RealLabel = tk.Label

def playmusic():
    winsound.PlaySound(MUSIC, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)

def musictoggle(): # toggles the music ON/OFF
    global music_on
    if music_on:
        winsound.PlaySound(None, winsound.SND_PURGE) # stops the music
        music_on = False
    else:
        playmusic() # starts the music
        music_on = True
    for b in musicbuttons:
        b.config(text="Mute Music" if music_on else "Play Music")

def gojokes():
    winsound.PlaySound(None, winsound.SND_PURGE) # stops the music
    showframe(jokepage)

def goback():
    if music_on: # only restarts it if the user hasn't muted it
        playmusic()
    showframe(mainmenu)
    

# main menu frame, this is the frame that shows when the user first runs the program
mainmenu = tk.Canvas(root, width=1080, height=720, bd=0, highlightthickness=0)
mainmenu.create_image(0, 0, image=beachbg, anchor="nw") # background of the frame
mainmenu.create_text(544, 154, text="Alex's Jokes!", font=("Gill Sans Ultra Bold", 30), fill="#2B1B17")
mainmenu.create_text(540, 150, text="Alex's Jokes!", font=("Gill Sans Ultra Bold", 30), fill="#FFD23F")
startbutton = tk.Button(mainmenu, text="START!", font=("Berlin Sans FB Demi", 24), fg="#2B1B17", bg="#FFD23F", command=gojokes)
startbutton.place(relx=0.5, rely=0.65, anchor="center")
backbutton = tk.Button(mainmenu, text="QUIT!", font=("Berlin Sans FB Demi", 20), fg="#2B1B17", bg="#FFD23F", command=quit)
backbutton.place(relx=0.5, rely=0.8, anchor="center")
mainmenu.place(x=0, y=0)

# a frame used to display all the jokes (the main frame basically)
jokepage = tk.Canvas(root, width=1080, height=720, bd=0, highlightthickness=0)
jokepage.create_image(0, 0, image=circusbg, anchor="nw")   # background of the frame
jokepage.create_image(648, 216, image=speech_photo, anchor="center")  # speech bubble
jokepage.create_image(216, 576, image=lion_photo, anchor="center")    # alex, put after the speech bubble so he will stay ontop no matter what
jokelabel = tk.Label(jokepage, text="", font=("Berlin Sans FB Demi", 20), fg="black", bg="white", wraplength=400, justify="center")
jokelabel.place(x=650, y=135, anchor="center")
punchlinelabel = tk.Label(jokepage, text="", font=("Berlin Sans FB Demi", 20, "bold"), fg="black", bg="white", wraplength=400, justify="center")
punchlinelabel.place(x=650, y=235, anchor="center")
displayjoke = tk.Button(jokepage, text="Alex, Tell me a joke", font=("Berlin Sans FB Demi", 20), fg="#2B1B17", bg="#FFD23F", width=25, command=jokeGenerator)
displayjoke.place(x=860, y=446, width=270, height=58, anchor="center")
displaypunchline = tk.Button(jokepage, text="What's the Punchline?", font=("Berlin Sans FB Demi", 20), fg="#2B1B17", bg="#FFD23F", width=25, command=showJoke)
nextbutton = tk.Button(jokepage, text="Next Joke", font=("Berlin Sans FB Demi", 20), fg="#2B1B17", width=25, bg="#FFD23F", command=dependancybutton)
backbutton = tk.Button(jokepage, text="Back", font=("Berlin Sans FB Demi", 20), fg="#2B1B17", bg="#FFD23F", width=20, command=back)
backbutton.place(x=370, y=672, width=130, height=45, anchor="center")
jokepage.place(x=0, y=0)

for frame in (mainmenu,):
    b = tk.Button(frame, text="Mute Music", font=("Berlin Sans FB Demi", 12), fg="#2B1B17", bg="#FFD23F", command=musictoggle)
    b.place(relx=0.97, rely=0.03, anchor="ne")
    musicbuttons.append(b)

playmusic()

tk.Misc.tkraise(mainmenu) # <-- makes the main menu the first thing that shows when the program is ran
root.mainloop() # absolute necessity, keeps the window open