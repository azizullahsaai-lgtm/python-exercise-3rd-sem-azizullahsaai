import pyttsx3
import os

# Create TTS engine
engine = pyttsx3.init()

# Get text from user
text = input("Enter your text: ")

# Voice settings
engine.setProperty("rate", 150)      # Speech speed
engine.setProperty("volume", 1.0)    # Volume: 0.0 - 1.0

# Get available voices
voices = engine.getProperty("voices")

# Select first available voice
if voices:
    engine.setProperty("voice", voices[0].id)

# Output file
filename = "output.wav"

# Convert text to audio file
engine.save_to_file(text, filename)

# Run engine
engine.runAndWait()

# Check if file was created
if os.path.exists(filename):
    print(f"Audio file created successfully: {filename}")
else:
    print("Failed to create audio file.")