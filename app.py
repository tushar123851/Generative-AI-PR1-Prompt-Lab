
import os
import time
from datetime import datetime

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from llm_utils import generate_response
load_dotenv()

st.set_page_config(
    page_title="GenAI Prompt Lab",
    page_icon="🤖",
    layout="wide"
)

RESULTS_DIR = "results/task7"
os.makedirs(RESULTS_DIR, exist_ok=True)

FEEDBACK_FILE = os.path.join(RESULTS_DIR, "feedback.csv")

st.title("🤖 Generative AI — Prompt Lab")
st.caption("Explore prompting techniques, classify airline tweets, and evaluate AI responses.")

def save_feedback(user_name, technique, prompt, response, rating, feedback):
    row = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "user_name": user_name,
        "technique": technique,
        "prompt": prompt,
        "ai_response": response,
        "rating": rating,
        "feedback": feedback
    }

    new_df = pd.DataFrame([row])

    if os.path.exists(FEEDBACK_FILE):
        new_df.to_csv(FEEDBACK_FILE, mode="a", header=False, index=False)
    else:
        new_df.to_csv(FEEDBACK_FILE, index=False)

def call_gemini(prompt):
    try:
        result = generate_response(
            prompt,
            temperature=0.7,
            max_output_tokens=512
        )

        return result.get("response", "No response returned.")

    except Exception as error:
        return f"API Error: {error}"

tab1, tab2, tab3, tab4 = st.tabs([
    "🎮 Playground",
    "✈️ Tweet Classifier",
    "📊 Feedback Dashboard",
    "ℹ️ About"
])

# TAB 1: PLAYGROUND
with tab1:
    st.header("Prompt Playground")

    technique = st.selectbox(
        "Select Prompting Technique",
        [
            "Zero-shot",
            "One-shot",
            "Few-shot",
            "Role-based JSON",
            "Structured Rationale"
        ]
    )

    user_prompt = st.text_area(
        "Enter your prompt",
        placeholder="Example: Analyze this airline customer review..."
    )

    if st.button("Generate AI Response", key="playground_button"):
        if not user_prompt.strip():
            st.warning("Please enter a prompt.")
        else:
            if technique == "Zero-shot":
                final_prompt = user_prompt

            elif technique == "One-shot":
                final_prompt = (
                    "Example: Review: My flight was excellent. "
                    "Sentiment: Positive.\\n"
                    + user_prompt
                )

            elif technique == "Few-shot":
                final_prompt = (
                    "Examples:\\n"
                    "Review: The flight was wonderful. Sentiment: Positive.\\n"
                    "Review: My flight was delayed. Sentiment: Negative.\\n"
                    "Review: The flight was okay. Sentiment: Neutral.\\n"
                    + user_prompt
                )

            elif technique == "Role-based JSON":
                final_prompt = (
                    "Act as an airline customer sentiment analyst. "
                    "Return valid JSON with sentiment and explanation.\\n"
                    + user_prompt
                )

            else:
                final_prompt = (
                    "Analyze the request and provide a brief explanation "
                    "of the evidence supporting your answer. Do not provide "
                    "private chain-of-thought.\\n"
                    + user_prompt
                )

            with st.spinner("Generating response..."):
                response = call_gemini(final_prompt)

            st.subheader("AI Response")
            st.write(response)

            st.session_state["last_response"] = response
            st.session_state["last_prompt"] = user_prompt
            st.session_state["last_technique"] = technique

    if "last_response" in st.session_state:
        st.divider()
        st.subheader("Submit Feedback")

        user_name = st.text_input("Your name (optional)")
        rating = st.slider("Rate this response", 1, 5, 3)
        feedback = st.text_area("Your feedback")

        if st.button("Submit Feedback", key="feedback_button"):
            save_feedback(
                user_name,
                st.session_state["last_technique"],
                st.session_state["last_prompt"],
                st.session_state["last_response"],
                rating,
                feedback
            )
            st.success("Thank you! Your feedback has been saved.")

# TAB 2: TWEET CLASSIFIER
with tab2:
    st.header("Airline Tweet Sentiment Classifier")

    tweet = st.text_area(
        "Enter an airline tweet",
        placeholder="Example: The airline service was excellent!"
    )

    if st.button("Classify Tweet"):
        if not tweet.strip():
            st.warning("Please enter a tweet.")
        else:
            classification_prompt = f"""
            Classify the sentiment of this airline tweet.

            Tweet: {tweet}

            Return only one of these labels:
            Positive, Negative, Neutral.
            """

            with st.spinner("Classifying tweet..."):
                classification = call_gemini(classification_prompt)

            st.subheader("Predicted Sentiment")
            st.info(classification)

# TAB 3: FEEDBACK DASHBOARD
with tab3:
    st.header("Feedback Dashboard")

    if os.path.exists(FEEDBACK_FILE):
        feedback_data = pd.read_csv(FEEDBACK_FILE)

        if not feedback_data.empty:
            col1, col2, col3 = st.columns(3)

            col1.metric("Total Feedback", len(feedback_data))
            col2.metric(
                "Average Rating",
                round(feedback_data["rating"].mean(), 2)
            )
            col3.metric(
                "Positive Rating %",
                round(
                    (feedback_data["rating"] >= 4).mean() * 100,
                    2
                )
            )

            st.subheader("Feedback by Technique")

            technique_summary = (
                feedback_data.groupby("technique")
                .agg(
                    average_rating=("rating", "mean"),
                    feedback_count=("rating", "count")
                )
                .reset_index()
            )

            st.dataframe(technique_summary, use_container_width=True)

            st.bar_chart(
                technique_summary.set_index("technique")["average_rating"]
            )

            st.subheader("All Feedback")
            st.dataframe(feedback_data, use_container_width=True)

            csv_data = feedback_data.to_csv(index=False).encode("utf-8")

            st.download_button(
                "Download Feedback CSV",
                data=csv_data,
                file_name="feedback.csv",
                mime="text/csv"
            )
        else:
            st.info("No feedback has been submitted yet.")
    else:
        st.info("Feedback file is not available yet.")

# TAB 4: ABOUT
with tab4:
    st.header("About This Project")

    st.markdown("""
    ### Generative AI — PR1: Prompt Lab

    **Objective:** Explore how prompting techniques and model settings
    influence Generative AI responses.

    **Model:** Google Gemini

    **Prompting techniques:**
    - Zero-shot prompting
    - One-shot prompting
    - Few-shot prompting
    - Role-based JSON prompting
    - Structured rationale prompting

    **Application features:**
    - Interactive prompt playground
    - Airline tweet sentiment classification
    - User feedback collection
    - Feedback analytics and CSV download

    **Technology:** Python, Streamlit, Pandas, Gemini API.
    """)
