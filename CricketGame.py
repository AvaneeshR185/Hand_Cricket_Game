import pyttsx3
import pygame
import random
import time

six_location = "Cricket Game\\Commentary for a six.mp3"
wicket_location = "Cricket Game\\Wicket commentary.mp3"
pygame.mixer.init()


def speak(text):
    e = pyttsx3.init('sapi5')
    e.setProperty('rate', 150)
    e.say(text)
    e.runAndWait()
    newVoiceRate = 150
    e.setProperty('rate',newVoiceRate)
    try:
        e.stop()
    except Exception:
        pass

def play_the_audio(path):
    pygame.mixer.music.load(path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.08)

def toss():
    done = 0
    while done==0:
        userchoice = (input("Choose 1 for heads or 2 for tails: "))
        if userchoice=='1':
            userchoice="heads"
            done = 1 
        elif userchoice=='2':
            userchoice= "tails"
            done = 1
        else:
            speak("Invalid choice. Please provide a valid input.")
    speak(f"{userchoice} is the call.")

    result = random.randint(1,2)
    if result == 1:
        result = "heads"
        speak("And heads it is")
    else:
        result = "tails"
        speak("And tails it is")

    if result==userchoice:
        print("You have won the toss.")
        speak("You have won the toss. What would you like to do?")
        choice = int(input("Choose 1 to bat or 2 to ball first: "))
        if choice==1:
            choice= "bat"
        else:
            choice= "ball"
        speak(f"You have chosen to {choice} first.")
    else:
        print("You have lost the toss.")
        speak("You have lost the toss.")
        compchoice = random.randint(1,2)
        if compchoice==1:
            compchoice= "bat"
            choice = 'ball'
        else:
            compchoice= "ball"
            choice = 'bat'
        print(f"The computer has chosen to {compchoice} first.")
        speak(f"The computer has chosen to {compchoice} first.")
    return choice

def Comment(score):
    if score==1:
        x = random.randint(1,5)
        if x==1:
            speak("Pulls it down the ground for a single.")
        elif x==2:
            speak("Gets a little bat on it. Picks a single.")
        elif x==3:
            speak("Will get a single on that occasion.")
        elif x==4:
            speak("Eases it down the ground for a single.")
        elif x==5:
            speak("That's a nice looking shot but will only get a single there.")
    elif score==2:
        x = random.randint(1,5)
        if x==1:
            speak("Cracks that through the covers for a couple.")  
        elif x==2:
            speak("Nicely played down the ground for two runs.")
        elif x==3:
            speak("Good shot, they'll get a couple for that.")
        elif x==4: 
            speak("That's timed very well, two more added.")
        elif x==5:
            speak("Plays that into the gap and they'll come back for the second run.")
    elif score==3:
        x = random.randint(1,5)
        if x==1:
            speak("That's a lovely shot for three runs.")
        elif x==2:
            speak("Pierces the gap perfectly and gets three.")  
        elif x==3:
            speak("Exquisite timing on that one, three more runs.")
        elif x==4:
            speak("Beautifully played, that will go for three.")
        elif x==5:
            speak("Creamy drive through the covers for three runs.")
    elif score==4:
        x = random.randint(1,5)
        if x==1:
            speak("Crunches that through the covers for four!")  
        elif x==2:
            speak("That's a gorgeous boundary, four runs.")
        elif x==3:
            speak("Wow, what a shot! Four more added.")
        elif x==4:
            speak("That's gone all the way to the boundary for four.") 
        elif x==5:
            speak("Superb timing, that races away for four runs.")
    elif score==5:
        x = random.randint(1,4)
        if x==1:
            speak("Thats good running. Will pick up 5 runs.")
        elif x==2:
            speak("That's a great shot but five runs.")
        elif x==3:
            speak("That's a lovely run, five runs added.")
        elif x==4:
            speak("That's a gorgeous shot, five more.")
    elif score==6:
        play_the_audio(six_location)
        speak("Yeah. That's a great shot for a six.")
    elif score=='out':
        play_the_audio(wicket_location)
        speak("That was a fantastic delivery. A wicket was guaranteed on that one.")
    elif score=='toss':
        x = random.randint(1,3)
        if x==1:
            speak(" Hello and welcome to what should be an exciting contest here. We've got perfect conditions for cricket today. The captains are out in the middle for the all important toss. This wicket looks like it will have something in it for both batsmen and bowlers.")
        elif x==2:
            speak("Hey there and Welcome. Its all set for this match right here and there's a good atmosphere building up with the fans who are eager to see the match getting underway. Let's see how this toss goes about now.")
        elif x==3:
            speak("Hi there everyone. This is a great day to play cricket. We have both the captains out here in middle. This wicket looks very good to bat unless there is the due factor in the backend of the game. For now let's see how this toss goes on.")

def compinp():
    y = random.randint(1,6)
    return y

def userinp():
    done = 0
    while done==0:
        x = (input("Choose any number from 1 to 6: "))
        if x<'1' or x>'6' or x=='' :
            print("Please choose a value between 1 and 6.")
        else:
            done = 1
        print()
    return int(x)

def overize(balls):
    over = balls//6
    ball = balls%6
    overs = float(f'{over}.{ball}')
    return overs
   
def UserBatting():
    wickets = 0
    runs = 0
    i = 1
    while i<=balls and wickets<2:
        uc = userinp()
        cc = compinp()
        print(f"Your choice: {uc}\nComputer's choice: {cc}")
        if uc==cc:
            Comment('out')
            print("That's out.")
            wickets+=1
        elif wickets==2:
            print('Game Over. You have lost all your wickets.')
        else:
            Comment(uc)
            runs += uc
        print(f'After {overize(i)} overs.....')
        print(f"Your score: {runs}/{wickets}")
        if wickets!=0 and i%6==0:
            if i//6==1:
                speak(f'After one over, you have scored {runs} runs at the loss of {wickets} wicket.')
            else:
                speak(f'After {overize(i)} overs, you have scored {runs} runs at the loss of {wickets} wicket.')
        elif wickets==0 and i%6==0:
            if i//6==1:
                speak(f'After one over, you have scored {runs} runs without loss.')
            else:
                speak(f'After {overize(i)} overs, you have scored {runs} runs without loss.')
        i += 1
        print()
    return runs

def CompBatting():
    wickets = 0
    runs = 0
    i = 1
    while i<=balls and wickets<2:
        uc = userinp()
        cc = compinp()
        print(f"Your choice: {uc}\nComputer's choice: {cc}")
        if uc==cc:
            print("That's out.")
            Comment('out')
            wickets+=1
        elif wickets==2:
            print('Game Over. You have lost all your wickets.')
            break
        else:
            Comment(cc)
            runs += cc
        print(f"After {overize(i)} overs.....")
        print(f"Computer's Score = {runs}/{wickets}")
        if wickets!=0 and i%6==0:
            if i//6==1:
                speak(f'After one over, the computer has scored {runs} runs at the loss of {wickets} wicket.')
            else:
                speak(f'After {i//6} overs, the computer has scored {runs} runs at the loss of {wickets} wicket.')
        elif wickets==0 and i%6==0:
            if i//6==1:
                speak(f'After one over, the computer has scored {runs} runs without loss.')
            else:
                speak(f'After {i//6} overs, the computer has scored {runs} runs without loss.')
        i += 1
        print()
    return runs

# =========================================================================================================================================

Comment('toss')      
l = toss()
balls = 18

if l=='bat':
    print("You are batting now.")
    print()
    userscore = UserBatting()
    print("Your total score is: ",userscore)
    speak(f"Your total score is: {userscore}")
    print(f"Computer needs {userscore+1} runs to win.")
    speak(f"Computer needs {userscore+1} runs to win.")
    print()
    print("You are bowling now.")
    runs_needed = userscore+1
    runs = 0
    wickets = 0
    i = 1
    while runs<runs_needed and wickets<2 and i<=balls:
        uc = userinp()
        cc = compinp()
        print(f"Your choice: {uc}\nComputer's choice: {cc}")
        if uc==cc:
            print("That's out.")
            Comment('out')
            wickets += 1
        elif wickets==2:
            print('Game Over. You have lost all your wickets.')
            break
        else:
            Comment(cc)
            runs += cc
        more_runs_needed = runs_needed - runs
        print(f"After {overize(i)} overs.....")
        print(f"Computer's Score = {runs}/{wickets}")
        print(f"{more_runs_needed} runs needed to win.")
        if wickets!=0 and i%6==0:
            if i//6==1:
                speak(f'After one over, the computer has scored {runs} runs at the loss of {wickets} wicket.')
                speak(f'Computer needs {more_runs_needed} runs to win.')
            else:
                speak(f'After {i//6} overs, the computer has scored {runs} runs at the loss of {wickets} wicket.')
                speak(f'Computer needs {more_runs_needed} runs to win in {overize(balls)-(i//6)} overs.')
        elif wickets==0 and i%6==0:
            if i//6==1:
                speak(f'After one over, the computer has scored {runs} runs without loss.')
                speak(f'Computer needs {more_runs_needed} runs to win.')
            else:
                speak(f'After {i//6} overs, the computer has scored {runs} runs without loss.')
                speak(f'Computer needs {more_runs_needed} runs to win in {overize(balls)-(i//6)} overs.')
        i += 1
        print()
    final_total = runs 
    if final_total<runs_needed:
        print("Computer's final score: ",runs)
        print("Your final score: ",userscore)
        print()
        speak("Congradulations")
        print(f"You have won the match by {userscore-final_total} runs.")
        speak(f"You have won the match by {userscore-final_total} runs.")
    elif final_total==userscore:
        print("Computer's final score: ",runs)
        print("Your final score: ",userscore)
        print()
        print("Its a draw.")
        speak(f"As both the players have scored {userscore} runs , this match ends in a draw.")
    else:
        print("Computer's final score: ",runs)
        print("Your final score: ",userscore)
        print()
        print(f"You have lost the match.\nComputer won by {2-wickets} wicket.")
        speak(f"You have lost the match. Computer won by {2-wickets} wicket.")

else:
    print("You are bowling now.")
    print()
    compscore = CompBatting()
    print("Computer's total score is: ",compscore)
    speak(f"Computer's total score is: {compscore}")
    print(f"You need {compscore+1} runs to win.")
    speak(f"You need {compscore+1} runs to win.")
    print()
    print("You are batting now.")
    runs_needed = compscore+1
    runs = 0
    i = 1
    wickets = 0
    while runs<runs_needed and wickets<2 and i<=balls:
        uc = userinp()
        cc = compinp()
        print(f"Your choice: {uc}\nComputer's choice: {cc}")
        if uc==cc:
            print("That's out.")
            Comment('out')
            wickets += 1
        elif wickets==2:
            print('Game Over. All wickets are taken.')
            break
        else:
            Comment(uc)
            runs += uc
        print(f"After {overize(i)} overs.....")
        print(f"Computer's score = {runs}/{wickets}")
        more_runs_needed = runs_needed - runs
        if wickets!=0 and i%6==0:
            if i//6==1:
                speak(f'After 1 over, you have scored {runs} runs at the loss of {wickets} wicket.')
                speak(f'You need {runs_needed-runs} runs to win in {overize(balls)-(i//6)} overs.')
            else:
                speak(f'After {i//6} overs, you have scored {runs} runs at the loss of {wickets} wicket.')
                speak(f'You need {runs_needed-runs} runs to win in {overize(balls)-(i//6)} overs.')

        elif wickets==0 and i%6==0:
            if i//6==1:
                speak(f'After one over, you have scored {runs} runs without loss.')
            else:
                speak(f'After {i//6} overs, you have scored {runs} runs without loss.')
        i += 1
        print()
    final_total = runs
    if final_total<runs_needed:
        print("Computer's final score: ",compscore)
        print("Your final score: ",runs)
        print()
        print(f"You have lost the match.\nComputer won by {compscore-final_total} runs.")
        speak(f"You have lost the match. Computer won by {compscore-final_total} runs.")
    elif final_total==compscore:
        print("Computer's final score: ",compscore)
        print("Your final score: ",runs)
        print()
        print("Its a draw.")
        speak(f"As both the players have scored {compscore} runs , this match ends in a draw.")
    else:
        print("Computer's final score: ",compscore)
        print("Your final score: ",runs)
        print()
        print(f"You have won the match by {2-wickets} wicket.")
        speak("Congradulations!")
        speak(f"You have won the match by {2-wickets} wicket.")
    


    
            
    