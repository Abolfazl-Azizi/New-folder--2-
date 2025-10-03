import speech_recognition as sr
from pydub import AudioSegment
import math
import os

def convert_m4a_to_wav(m4a_path, wav_path):
    audio = AudioSegment.from_file(m4a_path, format="m4a")
    audio.export(wav_path, format="wav")
    print(f"✅ File converted to WAV: {wav_path}")

def audio_to_text_google_fa(file_path, output_file="output.txt", chunk_duration=60):
    recognizer = sr.Recognizer()

    # تبدیل M4A به WAV
    base, ext = os.path.splitext(file_path)
    wav_file = base + ".wav"
    if ext.lower() == ".m4a":
        convert_m4a_to_wav(file_path, wav_file)
    else:
        wav_file = file_path

    # بررسی طول فایل و تعداد تکه‌ها
    with sr.AudioFile(wav_file) as source:
        total_duration = source.DURATION
        num_chunks = math.ceil(total_duration / chunk_duration)

    print(f"⏳ Starting transcription ({int(total_duration)} seconds)...")
    text_output = ""

    with sr.AudioFile(wav_file) as source:
        for i in range(num_chunks):
            audio_data = recognizer.record(source, duration=chunk_duration)

            try:
                text_chunk = recognizer.recognize_google(audio_data, language="fa-IR")
                text_output += text_chunk + " "
            except sr.UnknownValueError:
                text_output += "[ناشناخته] "
            except sr.RequestError as e:
                print(f"❌ مشکل در اتصال به سرویس گوگل: {e}")
                break

            percent = int(((i + 1) / num_chunks) * 100)
            print(f"📄 Progress: {percent}%")

    # ذخیره متن نهایی
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text_output)

    print(f"✅ Transcription complete! Text saved in {output_file}")


if __name__ == "__main__":
    file_path = "audio.m4a"  # مسیر فایل M4A طولانی
    audio_to_text_google_fa(file_path)
