# main.py - DigiDhobi Daily Reel Maker
# Chalane ke liye: python main.py

import os
import random
import datetime
from gtts import gTTS
from moviepy.editor import ImageClip, TextClip, CompositeVideoClip, AudioFileClip
from PIL import Image, ImageDraw, ImageFont

OUTPUT_FOLDER = "output"
ASSETS_FOLDER = "assets"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

BUSINESS_NAME = "DigiDhobi"
PHONE = "9625035115"

# AGENT 1: SCRIPT
class ScriptAgent:
    def get_script(self):
        offers = [
            {"hook": "Kapde dhulwane me ab tension khatam!", "offer": "Aaj sirf Rs 10 se shuru! Pehla order FREE Pickup!", "cta": "Abhi App Download Karo - DigiDhobi"},
            {"hook": "Bedsheet, Curtain, Shoes sab ek jagah!", "offer": "3 Kg Kapde sirf Rs 99 me! Free Home Delivery!", "cta": "Order karo DigiDhobi App se"},
            {"hook": "Mummy ke liye best surprise!", "offer": "Is hafte Dry Cleaning par 30% OFF!", "cta": "Call karo 9625035115"},
            {"hook": "Delhi NCR me No.1 Laundry!", "offer": "Same Day Delivery! Kapde 24 ghante me wapas!", "cta": "DigiDhobi - Premium Laundry"},
            {"hook": "Ghar baithe kapde dhulwao!", "offer": "Pehle 3 Orders par 50% Discount!", "cta": "Link Bio me hai, Download karo"},
        ]
        today = datetime.datetime.now().day
        return offers[today % len(offers)]

# AGENT 2: VOICE
class VoiceAgent:
    def make_voice(self, script, filename="voice.mp3"):
        text = f"{script['hook']} {script['offer']} {script['cta']}"
        tts = gTTS(text=text, lang='hi', slow=False)
        tts.save(filename)
        print("Voice ban gayi")
        return filename

# AGENT 3: POSTER + SUBTITLE
class PosterAgent:
    def make_poster(self, script, bg_image, output_image="poster.jpg"):
        img = Image.open(bg_image).convert("RGB")
        img = img.resize((1080, 1920))
        draw = ImageDraw.Draw(img)
        # Neeche black patti
        draw.rectangle([0, 1100, 1080, 1920], fill=(0, 0, 0))
        try:
            font_big = ImageFont.truetype("arial.ttf", 80)
            font_mid = ImageFont.truetype("arial.ttf", 60)
            font_small = ImageFont.truetype("arial.ttf", 45)
        except:
            font_big = ImageFont.load_default()
            font_mid = font_big
            font_small = font_big
        draw.text((80, 1150), BUSINESS_NAME, fill="yellow", font=font_big)
        draw.text((80, 1280), script['hook'], fill="white", font=font_mid)
        draw.text((80, 1450), script['offer'], fill="white", font=font_mid)
        draw.text((80, 1650), script['cta'], fill="#00FF00", font=font_mid)
        draw.text((80, 1780), f"Call: {PHONE}", fill="white", font=font_small)
        img.save(output_image)
        return output_image

# AGENT 4: VIDEO
class VideoAgent:
    def make_video(self, poster_image, audio_file, output_video):
        audio = AudioFileClip(audio_file)
        duration = audio.duration + 1
        clip = ImageClip(poster_image).set_duration(duration)
        final = clip.set_audio(audio)
        final.write_videofile(output_video, codec="libx264", audio_codec="aac", fps=24)
        print(f"Video READY: {output_video}")
        return output_video

# MANAGER
def main():
    print("DAILY PROMOTION AGENT START")
    today_str = datetime.datetime.now().strftime("%d-%m-%Y")
    script = ScriptAgent().get_script()
    print(f"Aaj ki script: {script}")
    voice_file = f"output/voice_{today_str}.mp3"
    VoiceAgent().make_voice(script, voice_file)
    bg_images = [f for f in os.listdir(ASSETS_FOLDER) if f.endswith(('.jpg','.png','.jpeg'))]
    if not bg_images:
        print("ERROR: assets folder me photo dalo")
        return
    bg_path = os.path.join(ASSETS_FOLDER, random.choice(bg_images))
    poster_file = f"output/poster_{today_str}.jpg"
    PosterAgent().make_poster(script, bg_path, poster_file)
    video_file = f"output/DigiDhobi_Promo_{today_str}.mp4"
    VideoAgent().make_video(poster_file, voice_file, video_file)
    print("HO GAYA!")

if __name__ == "__main__":
    main()
