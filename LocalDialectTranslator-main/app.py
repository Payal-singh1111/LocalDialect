# # app.py
# from flask import Flask, request, jsonify, render_template
# import speech_recognition as sr
# from translate import translate_hindi_to_english
# from pydub import AudioSegment
# import tempfile
# import os
# import traceback

# app = Flask(__name__)

# @app.route("/")
# def index():
#     return render_template("index.html")

# def convert_to_wav(input_path: str, output_path: str):
#     """
#     Use pydub (ffmpeg) to convert any input audio format to 16-bit PCM WAV.
#     """
#     audio = AudioSegment.from_file(input_path)
#     # ensure 16k or 16-bit PCM sample rate accepted by speech_recognition
#     audio = audio.set_frame_rate(16000).set_channels(1).set_sample_width(2)
#     audio.export(output_path, format="wav")

# @app.route("/translate_audio", methods=["POST"])
# def translate_audio():
#     try:
#         file = request.files.get("file")
#         if not file:
#             return jsonify({"error": "No audio file sent"}), 400

#         # Save uploaded blob to a temp file (auto extension may be webm/ogg/wav etc.)
#         with tempfile.NamedTemporaryFile(delete=False, suffix=".tmp") as tmp_in:
#             tmp_in.write(file.read())
#             tmp_in_path = tmp_in.name

#         # Convert to WAV
#         tmp_wav_fd, tmp_wav_path = tempfile.mkstemp(suffix=".wav")
#         os.close(tmp_wav_fd)
#         try:
#             convert_to_wav(tmp_in_path, tmp_wav_path)
#         except Exception as e:
#             # conversion failed
#             os.remove(tmp_in_path)
#             if os.path.exists(tmp_wav_path):
#                 os.remove(tmp_wav_path)
#             return jsonify({"error": "Audio conversion failed", "details": str(e)}), 500

#         # Use speech_recognition to transcribe
#         recognizer = sr.Recognizer()
#         with sr.AudioFile(tmp_wav_path) as source:
#             audio_data = recognizer.record(source)

#         try:
#             hindi_text = recognizer.recognize_google(audio_data, language="hi-IN")
#         except sr.UnknownValueError:
#             hindi_text = ""
#         except sr.RequestError as e:
#             # API/network error
#             hindi_text = ""
#             # cleanup
#             os.remove(tmp_in_path)
#             os.remove(tmp_wav_path)
#             return jsonify({"error": "Speech recognition API error", "details": str(e)}), 500

#         # Translate
#         translation = ""
#         if hindi_text:
#             try:
#                 translation = translate_hindi_to_english(hindi_text)
#             except Exception as e:
#                 # translation model error
#                 traceback_str = traceback.format_exc()
#                 os.remove(tmp_in_path)
#                 os.remove(tmp_wav_path)
#                 return jsonify({"error": "Translation failed", "details": str(e), "trace": traceback_str}), 500

#         # cleanup
#         if os.path.exists(tmp_in_path):
#             os.remove(tmp_in_path)
#         if os.path.exists(tmp_wav_path):
#             os.remove(tmp_wav_path)

#         return jsonify({"hindi_text": hindi_text, "translation": translation})

#     except Exception as e:
#         traceback_str = traceback.format_exc()
#         return jsonify({"error": "Server error", "details": str(e), "trace": traceback_str}), 500

# if __name__ == "__main__":
#     # production: use gunicorn or similar
#     app.run(debug=True, port=5000)




# from flask import Flask, request, jsonify, render_template
# import speech_recognition as sr
# from translate import translate_hindi_to_english
# from pydub import AudioSegment
# from pydub.utils import which
# import tempfile
# import os
# import traceback
# import imageio_ffmpeg
# # Tell pydub to use the ffmpeg binary from imageio_ffmpeg
# AudioSegment.converter = imageio_ffmpeg.get_ffmpeg_exe()
# AudioSegment.ffprobe = imageio_ffmpeg.get_ffmpeg_exe()


# ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

# # Assign ffmpeg path for both converter and ffprobe
# AudioSegment.converter = ffmpeg_path
# AudioSegment.ffmpeg = ffmpeg_path
# AudioSegment.ffprobe = ffmpeg_path 
# app = Flask(__name__)

# @app.route("/")
# def index():
#     return render_template("index.html")

# def convert_to_wav(input_path: str, output_path: str):
#     """
#     Converts any audio format to 16-bit PCM WAV with mono channel and 16k sample rate.
#     """
#     audio = AudioSegment.from_file(input_path)
#     audio = audio.set_frame_rate(16000).set_channels(1).set_sample_width(2)
#     audio.export(output_path, format="wav")

# @app.route("/translate_audio", methods=["POST"])
# def translate_audio():
#     try:
#         file = request.files.get("file")
#         if not file:
#             return jsonify({"error": "No audio file sent"}), 400

#         # Save uploaded file temporarily
#         with tempfile.NamedTemporaryFile(delete=False, suffix=".tmp") as tmp_in:
#             tmp_in.write(file.read())
#             tmp_in_path = tmp_in.name

#         # Convert to WAV
#         tmp_wav_fd, tmp_wav_path = tempfile.mkstemp(suffix=".wav")
#         os.close(tmp_wav_fd)

#         try:
#             convert_to_wav(tmp_in_path, tmp_wav_path)
#         except Exception as e:
#             os.remove(tmp_in_path)
#             os.remove(tmp_wav_path)
#             return jsonify({"error": "Audio conversion failed", "details": str(e)}), 500

#         # Transcribe using Google Speech Recognition
#         recognizer = sr.Recognizer()
#         with sr.AudioFile(tmp_wav_path) as source:
#             audio_data = recognizer.record(source)

#         try:
#             hindi_text = recognizer.recognize_google(audio_data, language="hi-IN")
#         except sr.UnknownValueError:
#             hindi_text = ""
#         except sr.RequestError as e:
#             os.remove(tmp_in_path)
#             os.remove(tmp_wav_path)
#             return jsonify({"error": "Speech recognition API error", "details": str(e)}), 500

#         # Translate text
#         translation = ""
#         if hindi_text:
#             try:
#                 translation = translate_hindi_to_english(hindi_text)
#             except Exception as e:
#                 traceback_str = traceback.format_exc()
#                 os.remove(tmp_in_path)
#                 os.remove(tmp_wav_path)
#                 return jsonify({"error": "Translation failed", "details": str(e), "trace": traceback_str}), 500

#         # Cleanup
#         os.remove(tmp_in_path)
#         os.remove(tmp_wav_path)

#         return jsonify({"hindi_text": hindi_text, "translation": translation})

#     except Exception as e:
#         traceback_str = traceback.format_exc()
#         return jsonify({"error": "Server error", "details": str(e), "trace": traceback_str}), 500

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)




# from flask import Flask, request, jsonify, render_template
# import speech_recognition as sr
# from translate import translate_hindi_to_english
# import subprocess
# import tempfile
# import os
# import imageio_ffmpeg
# from flask_cors import CORS

# app = Flask(__name__)
# CORS(app)

# # Path to ffmpeg binary from imageio (no need to install system-wide ffmpeg)
# ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/translate_audio", methods=["POST"])
# def translate_audio():
#     try:
#         file = request.files.get("file")
#         if not file:
#             return jsonify({"error": "No audio file sent"}), 400

#         # Save uploaded file temporarily
#         with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as tmp_in:
#             file.save(tmp_in)
#             tmp_in_path = tmp_in.name

#         # Convert to wav with ffmpeg
#         tmp_wav_fd, tmp_wav_path = tempfile.mkstemp(suffix=".wav")
#         os.close(tmp_wav_fd)

#         subprocess.run([
#             ffmpeg_path,
#             "-i", tmp_in_path,
#             "-ar", "16000",  # sample rate
#             "-ac", "1",      # mono
#             "-f", "wav",
#             tmp_wav_path
#         ], check=True)

#         # Speech recognition
#         recognizer = sr.Recognizer()
#         with sr.AudioFile(tmp_wav_path) as source:
#             audio_data = recognizer.record(source)

#         try:
#             hindi_text = recognizer.recognize_google(audio_data, language="hi-IN")
#         except sr.UnknownValueError:
#             hindi_text = ""
#         except sr.RequestError as e:
#             cleanup_files([tmp_in_path, tmp_wav_path])
#             return jsonify({"error": "Speech recognition API error", "details": str(e)}), 500

#         # Translation
#         translation = translate_hindi_to_english(hindi_text) if hindi_text else ""

#         cleanup_files([tmp_in_path, tmp_wav_path])

#         return jsonify({"hindi_text": hindi_text, "translation": translation})

#     except Exception as e:
#         return jsonify({"error": "Server error", "details": str(e)}), 500

# def cleanup_files(paths):
#     for p in paths:
#         try:
#             os.remove(p)
#         except FileNotFoundError:
#             pass

# if __name__ == "__main__":
#     app.run(debug=True, port=5000)






from flask import Flask, request, jsonify, render_template
import speech_recognition as sr
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import subprocess
import io
import imageio_ffmpeg
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# FFmpeg path
ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

# Load translation model (Hindi → English)
model_name = "Helsinki-NLP/opus-mt-hi-en"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def translate_hindi_to_english(hindi_text):
    inputs = tokenizer(hindi_text, return_tensors="pt", padding=True)
    outputs = model.generate(**inputs)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/translate_audio", methods=["POST"])
def translate_audio():
    try:
        file = request.files.get("file")
        if not file:
            return jsonify({"error": "No audio file sent"}), 400

        # Convert webm → wav in memory
        webm_data = file.read()
        ffmpeg_cmd = [
            ffmpeg_path,
            "-i", "pipe:0",
            "-ar", "16000",
            "-ac", "1",
            "-f", "wav",
            "pipe:1"
        ]

        process = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        wav_data, _ = process.communicate(input=webm_data)

        # Speech recognition
        recognizer = sr.Recognizer()
        audio_file = sr.AudioFile(io.BytesIO(wav_data))
        with audio_file as source:
            audio_data = recognizer.record(source)

        hindi_text = recognizer.recognize_google(audio_data, language="hi-IN")
        english_text = translate_hindi_to_english(hindi_text)

        return jsonify({"hindi_text": hindi_text, "english_text": english_text})

    except sr.UnknownValueError:
        return jsonify({"error": "Could not understand audio"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)

