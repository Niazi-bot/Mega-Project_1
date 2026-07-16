import queue          # Store audio data safely between different parts of the program
import time           # Use time functions like sleep() and delays
import wave           # Save and read .wav audio files
import webbrowser     # Open websites in your default browser
import sounddevice as sd   # Record audio from the microphone and play sound
import speech_recognition as sr   # Change your voice into text
import pyttsx3        # Change text into voice

engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


def speak(text):
    print(f"Niazi: {text}")
    engine.stop()
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    time.sleep(0.7) # Give microphone time to become available again

recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8

audio_queue = queue.Queue()

def callback(indata, frames, time_info, status):
    if status:
        print(status)
    audio_queue.put(bytes(indata))


def record_audio(filename="voice.wav", duration=2):
    samplerate = 16000
    print("\nListening...")
    wf = wave.open(filename, "wb")
    wf.setnchannels(1)
    wf.setsampwidth(2)  # int16 = 2 bytes
    wf.setframerate(samplerate)

    with sd.RawInputStream(
            samplerate=samplerate,
            blocksize=8000,
            dtype="int16",
            channels=1,
            callback=callback):
        start = time.time()

        while time.time() - start < duration:
            data = audio_queue.get()
            wf.writeframes(data)

    wf.close()


def take_command():
    record_audio()

    with sr.AudioFile("voice.wav") as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.1)
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio).lower()
        print("You said:", text)
        return text

    except sr.UnknownValueError:
        print("Couldn't understand.")
        return ""

    except sr.RequestError:
        speak("Internet connection error.")
        return ""


def main():
    speak("Initializing Niazi Voice Assistant")

    while True:
        wake_word = take_command()
        if not wake_word:
            continue
        print("Wake Word:", wake_word)

        if wake_word in ["stop", "exit", "goodbye"]:
            speak("Goodbye.")
            break

        if any(word in wake_word for word in ["hello", "hi", "hey", "niazi", "saad", "hamza", "zain dalla", "khan"]):
            print("word detected! hello niazi what can i do")
            speak("Yeah")
            command = take_command()

            if not command:
                continue
            if "open google" in command:
                speak("Opening Google")
                webbrowser.open("https://www.google.com")
            elif "open youtube" in command:
                speak("Opening YouTube")
                webbrowser.open("https://www.youtube.com")
            elif "open facebook" in command:
                speak("Opening Facebook")
                webbrowser.open("https://www.facebook.com")
            elif "open instagram" in command:
                speak("Opening Instagram")
                webbrowser.open("https://www.instagram.com")                
            elif "how are you" in command:
                speak("I am fine. Thank you.")
            elif "your name" in command:
                speak("My name is Niazi.")
            elif "how are you" in command:
                speak("I am fine. Thank you.")
            elif "your name" in command:
                speak("My name is Niazi.")
            elif "exit" in command or "goodbye" in command or "stop" in command:
                speak("Goodbye.")
                break
            else:
                speak("Sorry, I didn't understand.")


if __name__ == "__main__":
    main()

