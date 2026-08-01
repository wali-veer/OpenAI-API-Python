import pyttsx3

text = "Hallo, dies dient dazu, die Transkriptions- und Übersetzungsfunktion der KI zu testen. Diese Audiodatei wurde programmgesteuert erstellt. Das Python-Skript ist im GitHub-Repository verfügbar."

engine = pyttsx3.init()

# Try to set a German voice if available
voices = engine.getProperty("voices")
for voice in voices:
    if "de" in voice.id.lower() or "german" in voice.name.lower():
        engine.setProperty("voice", voice.id)
        break

engine.save_to_file(text, "german_test_audio.wav")
engine.runAndWait()

print("Audio file created: german_test_audio.wav")
