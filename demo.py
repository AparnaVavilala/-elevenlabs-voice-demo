from elevenlabs.client import ElevenLabs

API_KEY = "sk_596231847e91702729ed4d06841294a0466296f91ef677e9"   # paste your ElevenLabs API key here
client  = ElevenLabs(api_key=API_KEY)

def text_to_speech(text, output_file="aparna_demo.mp3"):
    print("Converting text to speech...")
    audio = client.text_to_speech.convert(
        voice_id      = "JBFqnCBsd6RMkjVDRZzb",
        model_id      = "eleven_multilingual_v2",
        text          = text,
        output_format = "mp3_44100_128",
    )
    with open(output_file, "wb") as f:
        for chunk in audio:
            f.write(chunk)
    print(f"Done! File saved: {output_file}")

sample_text = """
Hello! This is Aparna Vavilala demonstrating the ElevenLabs
Text to Speech API. Voice AI can transform healthcare
communication for patients who struggle with text.
"""

text_to_speech(sample_text, "aparna_demo.mp3")