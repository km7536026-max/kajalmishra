from moviepy import VideoFileClip
import speech_recognition as sr 
import pyttsx3

video = VideoFileClip("C:\\Users\\VIVEK SHUKLA\\OneDrive\\Desktop\\KM\\dsa.mp4") 

audio_file = video.audio
audio_file.write_audiofile("11.wav") 

r = sr.Recognizer() 

with sr.AudioFile("11.wav") as source:
     data = r.record(source) 

     text = r.recognize_google(data)

     print("\n The resultant text from video is:\n")
     print(text)

     
engine =pyttsx3.init()
engine.runAndWait()