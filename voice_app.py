import streamlit as st
from agent import process_input, questions, intro
from gtts import gTTS
import base64

# ---------------- SPEAK FUNCTION ----------------
def speak(text):
    tts = gTTS(text=text, lang='en')
    filename = "temp_audio.mp3"
    tts.save(filename)

    with open(filename, "rb") as f:
        audio_bytes = f.read()

    b64 = base64.b64encode(audio_bytes).decode()

    audio_html = f"""
    <audio autoplay controls>
        <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
    </audio>
    """

    st.markdown(audio_html, unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "q_index" not in st.session_state:
    st.session_state.q_index = -len(intro)
    st.session_state.answers = {}
    st.session_state.finished = False
    st.session_state.last_q = None
    st.session_state.play_audio = True

st.title("🩺 AI Healthcare Voice Agent")

# 🔊 Start button (unlocks browser audio)
if st.button("🔊 Start Call"):
    st.session_state.play_audio = True

# ---------------- MAIN FLOW ----------------
if not st.session_state.finished:

    # INTRO + QUESTIONS FLOW
    if st.session_state.q_index < 0:
        current_text = intro[st.session_state.q_index + len(intro)]
    else:
        current_text = questions[st.session_state.q_index]

    # Detect new question
    if st.session_state.last_q != current_text:
        st.session_state.last_q = current_text
        st.session_state.play_audio = True

    # 💬 Chat UI
    st.chat_message("assistant").write(current_text)

    # 🔊 AUDIO TRIGGER
    if st.session_state.play_audio:
        speak(current_text)
        st.session_state.play_audio = False

    # USER INPUT
    user_input = st.text_input(
        "Your answer:",
        key=f"input_{st.session_state.q_index}"
    )

    if user_input:

        st.chat_message("user").write(user_input)

        # INTRO HANDLING
        if st.session_state.q_index < 0:
            response = "Great, thank you. Let’s begin."

            st.chat_message("assistant").write(response)
            speak(response)

            st.session_state.q_index += 1
            st.session_state.last_q = None
            st.rerun()

        # NORMAL FLOW
        else:
            result = process_input(user_input, current_text)

            if result["answer"] is not None:

                st.session_state.answers[current_text] = result["answer"]

                st.chat_message("assistant").write(result["response"])
                speak(result["response"])

                st.session_state.q_index += 1

                if st.session_state.q_index >= len(questions):
                    st.session_state.finished = True

                st.session_state.last_q = None
                st.rerun()

            else:
                st.warning("⚠️ Please repeat clearly.")

    # 📊 Progress bar
    progress = max(0, st.session_state.q_index) / len(questions)
    st.progress(progress)

# ---------------- FINAL ----------------
if st.session_state.finished:

    st.success("✅ Call Completed Successfully")

    st.write("📊 Structured Responses:")
    st.json(st.session_state.answers)

    # 🧾 SUMMARY
    summary_text = "Thank you. Here is a summary of your responses."
    speak(summary_text)

    st.write("🧾 Summary:")
    for q, a in st.session_state.answers.items():
        st.write(f"- {q} → {a}")

    st.write(f"Completion: {len(st.session_state.answers)}/14")

    # 🔄 Restart
    if st.button("🔄 Restart"):
        st.session_state.q_index = -len(intro)
        st.session_state.answers = {}
        st.session_state.finished = False
        st.session_state.last_q = None
        st.session_state.play_audio = True
        st.rerun()