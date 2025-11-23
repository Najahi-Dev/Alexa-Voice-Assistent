import sys
import datetime
import os

missing_deps = []
try:
    import speech_recognition as sr
except Exception:
    sr = None
    missing_deps.append('SpeechRecognition')
try:
    import pyttsx3
except Exception:
    pyttsx3 = None
    missing_deps.append('pyttsx3')
try:
    import pywhatkit
except Exception:
    pywhatkit = None
    missing_deps.append('pywhatkit')
try:
    import wikipedia
except Exception:
    wikipedia = None
    missing_deps.append('wikipedia')
try:
    import pyjokes
except Exception:
    pyjokes = None
    missing_deps.append('pyjokes')

if missing_deps:
    print('Missing dependencies:', ', '.join(missing_deps))
    print('Install with:')
    print('  python -m pip install ' + ' '.join(missing_deps))
    # don't exit here — allow text fallback for environments without packages


# Initialize recognizer and TTS engine when available
listener = sr.Recognizer() if sr else None
engine = None
if pyttsx3:
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices') or []
        # choose a female voice if available
        if len(voices) > 1:
            engine.setProperty('voice', voices[1].id)
    except Exception:
        engine = None


def talk(text):
    """Speak text or print as fallback."""
    print('Alexa:', text)
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception:
            pass


def _listen_from_mic(timeout=5, phrase_time_limit=8):
    """Attempt to listen from microphone. Return recognized string or empty string."""
    if not sr:
        return ''
    try:
        with sr.Microphone() as source:
            print('Listening... (speak now)')
            if listener:
                listener.adjust_for_ambient_noise(source, duration=0.5)
                audio = listener.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            else:
                audio = None
            if audio is None:
                return ''
            text = listener.recognize_google(audio)
            return text.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't understand that.")
        return ''
    except sr.RequestError:
        print('Network error. Check your internet connection.')
        return ''
    except Exception as e:
        print('Microphone error or not available:', str(e))
        return ''


def take_command(fallback_to_text=True):
    """Return a command string. Uses microphone if available, otherwise falls back to text input."""
    cmd = ''
    # Try microphone first
    cmd = _listen_from_mic()
    if cmd:
        if 'alexa' in cmd:
            cmd = cmd.replace('alexa', '').strip()
            print('You said:', cmd)
        return cmd

    # Fallback to typed input if microphone not available or no speech detected
    if fallback_to_text:
        try:
            typed = input("Type command (or 'exit' to quit): ").strip()
            return typed.lower()
        except Exception:
            return ''
    return ''


def run_alexa_once():
    command = take_command()
    if not command:
        return

    if command == 'exit' or command == 'quit':
        raise KeyboardInterrupt

    try:
        if 'play' in command and pywhatkit:
            song = command.replace('play', '').strip()
            talk('Playing ' + song)
            try:
                pywhatkit.playonyt(song)
            except Exception as e:
                talk('Failed to play the requested song: ' + str(e))

        elif 'time' in command:
            now = datetime.datetime.now().strftime('%I:%M %p')
            talk('The current time is ' + now)

        elif 'who is' in command or 'who the heck is' in command:
            if not wikipedia:
                talk('Wikipedia is not available.')
            else:
                person = command.replace('who the heck is', '').replace('who is', '').strip()
                try:
                    info = wikipedia.summary(person, sentences=1)
                    print(info)
                    talk(info)
                except Exception as e:
                    talk('I could not find information: ' + str(e))

        elif 'date' in command:
            talk('Sorry, I have a headache.')

        elif 'are you single' in command:
            talk('I am in a relationship with Wi-Fi.')

        elif 'joke' in command:
            if pyjokes:
                talk(pyjokes.get_joke())
            else:
                talk('Jokes module not available.')

        else:
            talk('Please say the command again.')
    except Exception as e:
        talk('An error occurred while processing the command: ' + str(e))


def main():
    print('Starting Alexa-like assistant. Say "alexa" or type commands. Type "exit" to quit.')
    while True:
        try:
            run_alexa_once()
        except KeyboardInterrupt:
            print('\nExiting...')
            break


if __name__ == '__main__':
    main()


