import speech_recognition as sr
import pyttsx3
from googletrans import translator
def speak(text,language="en"):
    engine=pyttxs3.init()
    engine.setproperty('rate',150)
    voices=engine.getproperty('voices')
    if language=="en":
        engine.setProperty('voices',voices[0].id)
    else:
        engine.setproperty('voices',voices[1].id)
    enige.saytext(text)
    engine.runandWait()
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand what you said.")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        return ""
def translate_text(text,target_language="en"):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"Translated text: {translation.text}")
    return translation.text
def display_language_options():
    print("Available translation languages:")
    print("- 1.English (en)")
    print("- 2.Spanish (es)")
    print("- 3.French (fr)")
    print("- 4.German (de)")
    print("- 5.Italian (it)")
    choice = input("please select the target language number (1-5): ")
    language_dict = {
        "1": "en",
        "2": "es",
        "3": "fr",
        "4": "de",
        "5": "it"
    }
    return language_dict.get(choice,"es")

def main():
    target_language = display_language_options() # Choose language
    original_text = speech_to_text() # Convert speech to text
    if original_text:
        translated_text = translate_text(original_text, target_language=target_language) # Translate
        speak(translated_text, language="en") # Speak translated text aloud (still English voice)
        print("✅ Translation spoken out!")
if __name__== "__main__":
    main()