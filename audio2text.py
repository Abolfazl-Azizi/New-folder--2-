import whisper
import shutil
import sys

def check_ffmpeg():
    """بررسی می‌کنه که ffmpeg روی سیستم نصب هست یا نه"""
    if shutil.which("ffmpeg") is None:
        print("❌ خطا: برنامه ffmpeg روی سیستم شما نصب نیست.")
        print("🔧 برای حل مشکل:")
        print("1- به سایت https://ffmpeg.org/download.html بروید.")
        print("2- نسخه Windows را دانلود کنید (ffmpeg-release-essentials).")
        print("3- فایل را از حالت فشرده خارج کنید.")
        print("4- مسیر پوشه bin (که ffmpeg.exe داخلش است) را به متغیر PATH اضافه کنید.")
        print("⚠️ سپس دوباره برنامه را اجرا کنید.")
        sys.exit(1)

def audio_to_text(file_path, output_file="output.txt"):
    # اول چک کنیم ffmpeg نصب هست
    check_ffmpeg()

    # لود کردن مدل
    model = whisper.load_model("base")

    print("⏳ در حال پردازش فایل صوتی، صبر کنید ...")
    result = model.transcribe(file_path, language="fa")

    text = result["text"]

    # ذخیره متن در فایل
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"✅ تبدیل کامل شد! متن در فایل {output_file} ذخیره شد.")

if __name__ == "__main__":
    file_path = "1.mp3"  # مسیر یا نام فایل صوتی
    audio_to_text(file_path)
