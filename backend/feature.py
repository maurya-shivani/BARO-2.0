import datetime
import eel
import webbrowser
import pygame
import wikipedia
from backend.command import speak, takecommand
import pywhatkit as kit


# Initialize pygame on background music mixer
pygame.mixer.init()

# Define the function to play sound
@eel.expose
def play_assistant_sound():
    sound_file = r"frontend\assets\audio\start_sound.mp3"
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play()
    

# Greeting Function
def greetMe():
    hours = int(datetime.datetime.now().hour)
    if hours >= 0 and hours < 12:
        speak("Good Morning master")
    elif hours >= 12 and hours < 17:
        speak("Good Afternoon master")
    else:
        speak("Good Evening master")
    speak("I am Baro, How can I help you today?")


# Search on google
def searchGoogle(query):
    if "google" in query:
        speak("Searching from google......")
        import wikipedia as googleScrap
        query = query.replace("google search", "")
        query = query.replace("on google", "")
        query = query.strip()
        speak("This is what I found on Google for " + query)
        try:
            kit.search(query)
            result = googleScrap.summary(query, 1)
            speak(result)    
        except:
            speak("No speakable output available")
   
# Search on YouTube
def searchYoutube(query):
    if "youtube" in query:
        speak("Searching from Youtube......")
        query = query.replace("search youtube", "")
        query = query.replace("on youtube", "")
        # speak("This is what I found on YouTube for " + query)
        web ="https://www.youtube.com/results?search_query=" + query
        webbrowser.open(web)
        kit.playonyt(query)
        speak("Done, master")
    
# Search on Wikipedia
def searchWikipedia(query):
    if "wikipedia" in query:
        speak("Searching from wikipedia......")
        query = query.replace("search wikipedia", "")
        query = query.replace("on wikipedia", "")
        try:
            result = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia ..")    
            print(result)
            speak(result)
        except:
            speak("Sorry, I couldn't find any information on Wikipedia for " + query)
