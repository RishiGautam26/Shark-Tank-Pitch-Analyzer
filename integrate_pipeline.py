import argparse
from pathlib import Path

# project modules
from audio_analysis import analyze_audio
from speech_to_text import transcribe
from nlp_scoring import score_business
from shark_agents import persona_feedback


# --------------------------------
# End-to-end execution routine
# --------------------------------
def execute_pipeline(audio_path, save_folder):

    save_folder = Path(save_folder)
    save_folder.mkdir(exist_ok=True, parents=True)

    print("Running speech-to-text...")
    text_output = transcribe(audio_path)

    transcript_file = save_folder / f"{Path(audio_path).stem}_transcript.txt"
    transcript_file.write_text(text_output)

    print("Running tonal analysis...")
    audio_features = analyze_audio(audio_path, text_output)

    print("Scoring business relevance...")
    biz_metrics = score_business(text_output)

    # normalize expected key
    if "business_score" not in biz_metrics:
        biz_metrics["business_score"] = 0.0

    print("Creating persona-based feedback...")
    feedback_blocks, summary_tip = persona_feedback(
        text_output,
        audio_features,
        biz_metrics
    )

    # ---------------------------
    # Construct report content
    # ---------------------------
    report_content = [
        f"Source audio: {audio_path}",
        f"Tone metrics extracted: {audio_features}",
        f"Business scoring data: {biz_metrics}",
        "\nPersona Analysis:"
    ]

    for header, section_text in feedback_blocks.items():
        block = f"\n--- {header} ---\n{section_text}\n"
        report_content.append(block)

    report_content.append(f"Final Recommendation:\n{summary_tip}")

    final_report_path = save_folder / f"{Path(audio_path).stem}_analysis_report.txt"
    final_report_path.write_text("\n".join(report_content))

    print(f"Report saved to: {final_report_path}")

    return final_report_path


# --------------------------------
# CLI interface
# --------------------------------
def main():
    cli = argparse.ArgumentParser(description="Shark Tank pitch analysis pipeline")
    cli.add_argument("--input", required=True, help="Input WAV audio file")
    cli.add_argument("--out", default="demo_outputs", help="Target output directory")

    options = cli.parse_args()

    execute_pipeline(
        audio_path=options.input,
        save_folder=options.out
    )


if __name__ == "__main__":
    main()
