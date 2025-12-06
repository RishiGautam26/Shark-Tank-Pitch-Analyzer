src/
│
├── audio_analysis.py      # Calculates voice metrics like pitch, silence, energy variation
├── emotion_detector.py   # (Optional) Tone and sentiment recognition module
├── speech_to_text.py     # Converts spoken audio to text transcripts
├── nlp_scoring.py        # Analyzes and scores business-related content
├── shark_agents.py       # Produces multi-persona qualitative feedback
└── integrate_pipeline.py# Orchestrates the complete processing pipeline

requirements.txt          # Python dependency list
sample_data/              # Input folder for .wav audio samples
demo_outputs/             # Auto-generated reports and transcript files
pipeline_architecture.png# Optional visual flow of the pipeline
SharkTank_Pitch_Analyzer_Report.pdf  # Final written assignment submission


python -m venv venv
source venv/bin/activate       # For Windows: venv\Scripts\activate
pip install -r requirements.txt

python src/integrate_pipeline.py --input sample_data/pitch1.wav --out demo_outputs/

