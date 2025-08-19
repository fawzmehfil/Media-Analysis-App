import os
import uuid
import subprocess
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv

load_dotenv()

def convert_mp4_to_wav(mp4_path):
    wav_path = f"{os.path.splitext(mp4_path)[0]}_{uuid.uuid4().hex}.wav"
    subprocess.run(["ffmpeg", "-i", mp4_path, "-ar", "16000", "-ac", "1", wav_path], check=True)
    return wav_path

def extract_transcript(video_path):
    wav_path = convert_mp4_to_wav(video_path)

    speech_key = os.getenv("AZURE_SPEECH_KEY")
    service_region = os.getenv("AZURE_SPEECH_REGION")

    speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=service_region)
    audio_config = speechsdk.audio.AudioConfig(filename=wav_path)
    recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

    done = False
    transcript = []

    def recognized_cb(evt):
        if evt.result.text:
            transcript.append(evt.result.text)

    def stop_cb(evt):
        nonlocal done
        done = True

    recognizer.recognized.connect(recognized_cb)
    recognizer.session_stopped.connect(stop_cb)
    recognizer.canceled.connect(stop_cb)

    recognizer.start_continuous_recognition()
    while not done:
        pass
    recognizer.stop_continuous_recognition()

    os.remove(wav_path)
    return ' '.join(transcript)
