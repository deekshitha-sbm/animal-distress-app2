import streamlit as st
import librosa
import numpy as np

st.title("🐾 Animal Distress Detection System")

st.write("Upload an animal sound to analyze distress level.")

audio_file = st.file_uploader("Upload Audio File", type=["wav"])

if audio_file is not None:
    st.audio(audio_file)

    # Load audio
    y, sr = librosa.load(audio_file, duration=3)

    # Calculate loudness (RMS energy)
    rms = np.mean(librosa.feature.rms(y=y))

    st.write("Sound Energy Level:", rms)

    # Simple threshold logic
    if rms > 0.1:
        st.error("⚠ Possible Distress Detected!")
        st.write("Recommendation: Veterinary check suggested.")
    else:
        st.success("✅ Sound appears Normal.")









































        