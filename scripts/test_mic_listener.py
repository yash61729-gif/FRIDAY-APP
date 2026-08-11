import sys
import os

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

try:
    import speech_recognition as sr
except ImportError:
    print("[Error] speech_recognition package not installed. Run: pip install SpeechRecognition pyaudio")
    sys.exit(1)

def test_microphone_hardware():
    print("="*75)
    print("  ✦ F.R.I.D.A.Y. MICROPHONE HARDWARE PROBE & ACCURACY TEST ✦")
    print("="*75 + "\n")

    mics = sr.Microphone.list_microphone_names()
    print(f"Detected {len(mics)} audio device(s):")
    
    mic_idx = 0
    for idx, name in enumerate(mics):
        print(f"  [{idx}] {name}")
        name_lower = name.lower()
        if "microphone" in name_lower and not any(ex in name_lower for ex in ["speaker", "output", "multi-output"]):
            mic_idx = idx

    print(f"\n[Mic Probe] 🟢 Selected input microphone sensor at index [{mic_idx}]: '{mics[mic_idx]}'")

    r = sr.Recognizer()
    r.energy_threshold = 200
    r.dynamic_energy_threshold = False

    mic = sr.Microphone(device_index=mic_idx)

    print("\n[F.R.I.D.A.Y. Mic Sensor] 🟢 LISTENING NOW... Speak into your Mac microphone!")
    print("Try saying: 'Hello Friday, what time is it?'\n")

    try:
        with mic as source:
            r.adjust_for_ambient_noise(source, duration=0.6)
            print("[Mic Status] 🎙️ Audio stream open... Speak now!")
            audio = r.listen(source, timeout=8, phrase_time_limit=8)

        print("[Mic Status] ⚙️ Processing speech acoustics...")
        text = r.recognize_google(audio)
        print(f"\n✅ SUCCESS! Speech Recognized: \"{text}\"")

    except sr.WaitTimeoutError:
        print("\n🔴 Timeout: No speech sound detected within 8 seconds.")
    except sr.UnknownValueError:
        print("\n🔴 Audio captured, but speech could not be deciphered.")
    except Exception as e:
        print(f"\n🔴 Error: {e}")
        print("Please check macOS System Settings -> Privacy & Security -> Microphone -> Terminal / Python!")

if __name__ == "__main__":
    test_microphone_hardware()
