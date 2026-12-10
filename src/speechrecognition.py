from pathlib import Path
import whisper
import os


audio_folder = Path(__file__).resolve().parent.parent / "audio_files"
print("Audio folder:", audio_folder)
print("Does folder exist?", audio_folder.exists())
print("Files:", list(audio_folder.iterdir()))


model = whisper.load_model("base")

audioFile = "test_audio.mp3"
audio_path = audio_folder / audioFile


print("using device: ", model.device)

try:
    

    audio = whisper.load_audio(str(audio_path))
    audio = whisper.pad_or_trim(audio)
    print("file found")
    # make log-Mel spectrogram and move to the same device as the model
    mel = whisper.log_mel_spectrogram(audio, n_mels=model.dims.n_mels).to(model.device)

    # detect the spoken language
    _, probs = model.detect_language(mel)
    print(f"Detected language: {max(probs, key=probs.get)}")

    # decode the audio
    options = whisper.DecodingOptions()
    result = whisper.decode(model, mel, options)

    # print the recognized text
    print(result.text)
except Exception as e:
    print("Error type:", type(e).__name__)
    print("Error message:", e)


print("Python working directory:", os.getcwd())
print("Python script location:", os.path.dirname(os.path.abspath(__file__)))
#audio_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio_files")

print("Audio folder path:", audio_folder)

#print("Audio file path:", audioFile)
print("Does folder exist?", os.path.exists(audio_folder))

if os.path.exists(audio_folder):
    print("Files in folder:", os.listdir(audio_folder))
#result = model.transcribe("test_audio.mp3", fp16 = False)

