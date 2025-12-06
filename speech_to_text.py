import os


# ---------------------------------------
# Whisper-based speech recognition
# ---------------------------------------
def run_whisper_model(audio_file):
    """
    Attempt speech recognition using OpenAI Whisper.
    Returns transcribed text or None if unavailable.
    """
    try:
        import whisper

        speech_model = whisper.load_model("small")
        inference = speech_model.transcribe(audio_file)

        return inference.get("text")

    except Exception as failure:
        print("Whisper model could not be used:", failure)
        return None


# ---------------------------------------
# Public transcription API
# ---------------------------------------
def transcribe(audio_file):
    """
    Obtain transcript from Whisper.
    Fallback returns filename placeholder if transcription fails.
    """

    recognized_text = run_whisper_model(audio_file)

    if recognized_text:
        return recognized_text

    audio_name = os.path.basename(audio_file)
    return f"[Fallback transcript placeholder for {audio_name}]"


# ---------------------------------------
# CLI runner
# ---------------------------------------
if __name__ == "__main__":

    import argparse

    command_parser = argparse.ArgumentParser(description="Whisper STT wrapper")
    command_parser.add_argument("--input", required=True, help="Input audio file")

    parameters = command_parser.parse_args()

    spoken_text = transcribe(parameters.input)

    print(spoken_text)
