import pyttsx3
import os
import wave
import time

def generate_meeting():
    print("Initializing Text-to-Speech engine...")
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    
    print(f"Found {len(voices)} voices.")
    
    # Try to find a male and female voice, or just different voices
    # On many Windows systems, voices[0] is David (Male) and voices[1] is Zira (Female)
    voice1 = voices[0].id
    voice2 = voices[1].id if len(voices) > 1 else voices[0].id
    
    conversation = [
        (voice1, "Hi everyone, thanks for joining this quick sync. Let's discuss the SmartMeet project launch."),
        (voice2, "Hi Sarah. I've reviewed the backend code and the summarization accuracy is looking great."),
        (voice1, "That is good news, Mike. What about the frontend? Is the dark mode ready?"),
        (voice2, "Yes, the React components are polished and the Tailwind styling is complete. We just need to fix one bug in the file upload."),
        (voice1, "Okay, let's prioritize that bug fix. We need to demo this to the client by Friday."),
        (voice2, "Understood. I'll assign that to the team immediately. Also, we should run some load tests."),
        (voice1, "Agreed. Let's schedule the tests for tomorrow morning. Anything else?"),
        (voice2, "No, that covers it. I'll get back to work."),
        (voice1, "Great, thanks Mike. Meeting adjourned.")
    ]
    
    final_output = "sample_meeting.wav"
    temp_files = []
    
    print("Synthesizing speech...")
    for i, (voice_id, text) in enumerate(conversation):
        engine.setProperty('voice', voice_id)
        # Slow down slightly for clarity
        engine.setProperty('rate', 150) 
        
        filename = f"temp_{i}.wav"
        engine.save_to_file(text, filename)
        engine.runAndWait()
        temp_files.append(filename)
        print(f"Generated segment {i+1}/{len(conversation)}")
        
    # Merge WAV files
    print("Merging audio segments...")
    data = []
    params = None
    
    for infile in temp_files:
        try:
            w = wave.open(infile, 'rb')
            if not params:
                params = w.getparams()
            data.append(w.readframes(w.getnframes()))
            w.close()
            # Try to remove temp file, ignore error if locked
            try:
                os.remove(infile)
            except:
                pass
        except Exception as e:
            print(f"Error reading path {infile}: {e}")

    if params and data:
        output = wave.open(final_output, 'wb')
        output.setparams(params)
        for frames in data:
            output.writeframes(frames)
        output.close()
        print(f"\nSUCCESS: Generated 2-person meeting audio: {os.path.abspath(final_output)}")
    else:
        print("Failed to generate audio.")

if __name__ == "__main__":
    try:
        generate_meeting()
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Ensure 'pyttsx3' and 'pypiwin32' are installed: pip install pyttsx3 pypiwin32")
