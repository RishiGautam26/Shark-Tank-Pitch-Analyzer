import numpy as np
import librosa


# -------------------------------
# Audio I/O
# -------------------------------
def read_audio(path: str, target_sr: int = 22050):
    waveform, used_sr = librosa.load(path, sr=target_sr)
    return waveform, used_sr


# -------------------------------
# Silence / Pause Estimation
# -------------------------------
def compute_silence_ratio(signal, sample_rate, level_db=30):
    segments = librosa.effects.split(signal, top_db=level_db)

    active_samples = sum([seg[1] - seg[0] for seg in segments])
    spoken_duration = active_samples / sample_rate

    full_duration = len(signal) / sample_rate
    silent_duration = max(0.0, full_duration - spoken_duration)

    return silent_duration / full_duration


# -------------------------------
# Pitch Analysis
# -------------------------------
def analyze_pitch(signal, sr):
    try:
        pitches, mask, _ = librosa.pyin(
            signal,
            fmin=librosa.note_to_hz("C2"),
            fmax=librosa.note_to_hz("C7")
        )

        valid_pitches = pitches[~np.isnan(pitches)]

        if valid_pitches.size == 0:
            return {"mean_f0": 0.0, "std_f0": 0.0}

        return {
            "mean_f0": float(np.mean(valid_pitches)),
            "std_f0": float(np.std(valid_pitches))
        }

    except Exception:
        centroid = librosa.feature.spectral_centroid(y=signal, sr=sr)
        return {
            "mean_f0": float(np.mean(centroid)),
            "std_f0": float(np.std(centroid))
        }


# -------------------------------
# Energy Computation
# -------------------------------
def extract_energy(signal, frame=2048, hop=512):
    stft_matrix = librosa.stft(signal)
    amplitude = np.abs(stft_matrix)

    rms_vals = librosa.feature.rms(S=amplitude)

    return float(np.std(rms_vals)), float(np.mean(rms_vals))


# -------------------------------
# Speech Filler Counter
# -------------------------------
def detect_fillers(text, filler_words=None):

    if filler_words is None:
        filler_words = ["um", "uh", "umm", "like", "you know", "so", "actually"]

    processed_text = text.lower()

    occurrences = 0
    for f in filler_words:
        occurrences += processed_text.count(f)

    return occurrences


# -------------------------------
# Scoring Logic
# -------------------------------
def evaluate_tone(silence_ratio, pitch_data, rms_std, filler_hits, total_time):

    base_score = 50.0

    # Silence penalty
    base_score -= 30.0 * min(1.0, silence_ratio / 0.2)

    # Pitch variation bonus
    pitch_spread = pitch_data.get("std_f0", 0.0)
    base_score += 10.0 * min(1.0, pitch_spread / 20.0)

    # Energy stability bonus
    base_score += 10.0 * min(1.0, rms_std / 0.01)

    # Filler word penalty
    base_score -= 3.0 * min(10, filler_hits)

    final_score = max(0.0, min(100.0, base_score))
    return round(final_score, 2)


# -------------------------------
# High Level Analyzer
# -------------------------------
def run_audio_analysis(audio_path, transcript_text="", sample_rate=22050):

    audio_buffer, sr = read_audio(audio_path, sample_rate)
    clip_duration = len(audio_buffer) / sr

    silence = compute_silence_ratio(audio_buffer, sr)
    pitch_info = analyze_pitch(audio_buffer, sr)
    rms_std, rms_mean = extract_energy(audio_buffer)
    filler_count = detect_fillers(transcript_text)

    tone_value = evaluate_tone(
        silence,
        pitch_info,
        rms_std,
        filler_count,
        clip_duration
    )

    return {
        "pause_rate": silence,
        "pitch_mean": pitch_info.get("mean_f0", 0.0),
        "pitch_std": pitch_info.get("std_f0", 0.0),
        "energy_std": rms_std,
        "energy_mean": rms_mean,
        "filler_count": filler_count,
        "duration": clip_duration,
        "tone_score": tone_value
    }


# -------------------------------
# CLI Entry
# -------------------------------
if __name__ == "__main__":

    import argparse

    argument_parser = argparse.ArgumentParser(description="Audio tone analyzer")
    argument_parser.add_argument("--input", required=True)

    cli_args = argument_parser.parse_args()

    results = run_audio_analysis(cli_args.input)

    print(results)
