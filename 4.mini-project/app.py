
import streamlit as st
import pandas as pd
import os
import json
import re
from dotenv import load_dotenv
from groq import Groq

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI MCQ Quiz Generator",
    page_icon="📝",
    layout="wide"
)

st.title("📝 AI MCQ Quiz Generator")
st.write("Generate multiple-choice questions from your question bank using AI.")

# --------------------------------
# LOAD GROQ API KEY
# --------------------------------

load_dotenv()

try:
    GROQ_API_KEY = st.secrets.get("GROQ_API_KEY", None)
except Exception:
    GROQ_API_KEY = None

if not GROQ_API_KEY:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("Groq API key is missing. Add GROQ_API_KEY to your .env file or Streamlit Secrets.")
    st.stop()

client = Groq(api_key=GROQ_API_KEY)

MODEL_NAME = "openai/gpt-oss-120b"

# --------------------------------
# REQUIRED CSV COLUMNS
# --------------------------------

REQUIRED_COLUMNS = [
    "fact_id",
    "subject",
    "topic",
    "fact",
    "difficulty"
]

# --------------------------------
# CSV UPLOAD
# --------------------------------

st.sidebar.header("📂 Upload Question Bank")

uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_csv("data/topic_facts.csv")

except FileNotFoundError:
    st.error("Question bank file not found. Please upload a CSV file.")
    st.stop()

except pd.errors.EmptyDataError:
    st.error("The uploaded CSV file is empty.")
    st.stop()

except Exception as e:
    st.error(f"Unable to read CSV file: {e}")
    st.stop()

# --------------------------------
# DATA VALIDATION
# --------------------------------

missing_columns = [
    column for column in REQUIRED_COLUMNS
    if column not in df.columns
]

if missing_columns:
    st.error(
        "Invalid CSV file. Missing columns: "
        + ", ".join(missing_columns)
    )
    st.stop()

if df.empty:
    st.error("The CSV file contains no records.")
    st.stop()

# Remove rows with missing required information
df = df.dropna(subset=[
    "subject",
    "topic",
    "fact",
    "difficulty"
]).copy()

# Remove blank text values
for column in ["subject", "topic", "fact", "difficulty"]:
    df[column] = df[column].astype(str).str.strip()

df = df[
    (df["subject"] != "") &
    (df["topic"] != "") &
    (df["fact"] != "") &
    (df["difficulty"] != "")
].copy()

if df.empty:
    st.error("No valid question bank facts are available.")
    st.stop()

# --------------------------------
# QUESTION BANK PREVIEW
# --------------------------------

st.subheader("📋 Question Bank Preview")

st.success(f"Successfully loaded {len(df)} valid facts.")

st.dataframe(df, use_container_width=True)

# --------------------------------
# FILTER QUESTIONS
# --------------------------------

st.sidebar.header("🔍 Filter Questions")

subjects = sorted(df["subject"].unique())

selected_subject = st.sidebar.selectbox(
    "Select Subject",
    subjects
)

subject_df = df[df["subject"] == selected_subject]

topics = sorted(subject_df["topic"].unique())

selected_topic = st.sidebar.selectbox(
    "Select Topic",
    topics
)

difficulties = ["Easy", "Medium", "Hard"]

available_difficulties = [
    difficulty for difficulty in difficulties
    if difficulty in subject_df["difficulty"].values
]

if not available_difficulties:
    st.error("No valid difficulty levels are available.")
    st.stop()

selected_difficulty = st.sidebar.selectbox(
    "Select Difficulty",
    available_difficulties
)

# Apply filters using Pandas
filtered_df = df[
    (df["subject"] == selected_subject) &
    (df["topic"] == selected_topic) &
    (df["difficulty"] == selected_difficulty)
].copy()

st.subheader("📊 Filtered Question Bank")

st.write(f"Available facts: {len(filtered_df)}")

if filtered_df.empty:
    st.warning("No facts found for the selected filters.")
    st.stop()

st.dataframe(filtered_df, use_container_width=True)

# --------------------------------
# SELECT NUMBER OF QUESTIONS
# --------------------------------

st.subheader("⚙️ Quiz Settings")

number_of_questions = st.slider(
    "Number of Questions",
    min_value=1,
    max_value=len(filtered_df),
    value=min(5, len(filtered_df))
)

# --------------------------------
# GENERATE MCQS USING GROQ
# --------------------------------

def generate_mcqs(facts, number_of_questions):

    facts_text = []

    for _, row in facts.iterrows():
        facts_text.append({
            "fact_id": str(row["fact_id"]),
            "topic": row["topic"],
            "fact": row["fact"],
            "difficulty": row["difficulty"]
        })

    prompt = f"""
You are an expert educational MCQ question generator.

Generate exactly {number_of_questions} multiple-choice questions.

Use only the information in the facts provided below.

FACTS:
{json.dumps(facts_text, indent=2)}

STRICT RULES:
1. Generate one question for each supplied fact.
2. Each question must have exactly four options.
3. All four options must be unique.
4. Exactly one option must be correct.
5. The correct answer must be supported by the given fact.
6. The other three options must be plausible but incorrect.
7. Do not introduce unsupported facts.
8. Provide a short, one-line explanation.
9. Return valid JSON only.
10. Do not include Markdown formatting.

Use this exact JSON structure:

{{
    "questions": [
        {{
            "fact_id": "1",
            "question": "Question text?",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "answer": "Correct option",
            "explanation": "Short explanation."
        }}
    ]
}}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You generate accurate educational MCQs and return valid JSON only."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=6000,
        response_format={"type": "json_object"}
    )

    response_text = response.choices[0].message.content

    if not response_text:
        raise ValueError("The AI returned an empty response.")

    # Remove possible Markdown code fences
    response_text = response_text.strip()
    response_text = re.sub(r"^```(?:json)?\s*", "", response_text)
    response_text = re.sub(r"\s*```$", "", response_text)

    result = json.loads(response_text)

    if not isinstance(result, dict):
        raise ValueError("Invalid JSON structure.")

    questions = result.get("questions")

    if not isinstance(questions, list):
        raise ValueError("The AI response does not contain a questions list.")

    valid_questions = []
    rejected_count = 0

    required_fields = [
        "fact_id",
        "question",
        "options",
        "answer",
        "explanation"
    ]

    for question in questions:

        if not isinstance(question, dict):
            rejected_count += 1
            continue

        if not all(field in question for field in required_fields):
            rejected_count += 1
            continue

        options = question["options"]

        if not isinstance(options, list) or len(options) != 4:
            rejected_count += 1
            continue

        if not all(isinstance(option, str) and option.strip() for option in options):
            rejected_count += 1
            continue

        # Check for exactly four unique options
        cleaned_options = [option.strip() for option in options]

        if len(set(option.casefold() for option in cleaned_options)) != 4:
            rejected_count += 1
            continue

        answer = question["answer"]

        if not isinstance(answer, str) or not answer.strip():
            rejected_count += 1
            continue

        # Check that exactly one option matches the answer
        matching_options = [
            option for option in cleaned_options
            if option.casefold() == answer.strip().casefold()
        ]

        if len(matching_options) != 1:
            rejected_count += 1
            continue

        question["options"] = cleaned_options
        question["answer"] = matching_options[0]

        valid_questions.append(question)

    return valid_questions, rejected_count


# --------------------------------
# GENERATE QUIZ BUTTON
# --------------------------------

if st.button("🚀 Generate MCQ Quiz", type="primary"):

    selected_facts = filtered_df.head(number_of_questions)

    with st.spinner("AI is generating your questions. Please wait..."):

        try:
            questions, rejected_count = generate_mcqs(
                selected_facts,
                number_of_questions
            )

            st.session_state.questions = questions
            st.session_state.rejected_count = rejected_count
            st.session_state.quiz_started = False
            st.session_state.quiz_submitted = False

            if questions:
                st.success(
                    f"Successfully generated {len(questions)} valid questions!"
                )

                st.info(f"Rejected questions: {rejected_count}")

            else:
                st.error("No valid questions were generated.")

        except Exception as e:
            st.error(f"Error generating questions: {e}")


# --------------------------------
# QUIZ PREVIEW
# --------------------------------

if "questions" in st.session_state and st.session_state.questions:

    questions = st.session_state.questions

    st.divider()
    st.header("👀 Quiz Preview")

    st.write("Review the generated questions and reveal their answers.")

    for index, question in enumerate(questions):

        with st.expander(f"Question {index + 1}"):

            st.write(question["question"])

            for option_index, option in enumerate(question["options"]):
                st.write(f"{option_index + 1}. {option}")

            if st.button(
                f"Reveal Answer {index + 1}",
                key=f"reveal_{index}"
            ):
                st.success(f"Correct Answer: {question['answer']}")
                st.info(f"Explanation: {question['explanation']}")

    # --------------------------------
    # START QUIZ
    # --------------------------------

    if not st.session_state.quiz_started:

        if st.button("📝 Start Quiz", type="primary"):
            st.session_state.quiz_started = True
            st.session_state.quiz_submitted = False
            st.rerun()

    # --------------------------------
    # TAKE QUIZ
    # --------------------------------

    if st.session_state.quiz_started:

        st.divider()
        st.header("✍️ Take Your Quiz")

        with st.form("quiz_form"):

            user_answers = {}

            for index, question in enumerate(questions):

                st.write(
                    f"**Question {index + 1}: {question['question']}**"
                )

                user_answers[index] = st.radio(
                    "Choose your answer:",
                    question["options"],
                    key=f"answer_{index}",
                    index=None
                )

            submitted = st.form_submit_button("Submit Quiz")

        if submitted:

            score = 0
            results = []

            for index, question in enumerate(questions):

                user_answer = user_answers[index]
                correct_answer = question["answer"]

                is_correct = (
                    user_answer is not None and
                    user_answer == correct_answer
                )

                if is_correct:
                    score += 1

                results.append({
                    "Question": question["question"],
                    "Your Answer": user_answer or "Not Answered",
                    "Correct Answer": correct_answer,
                    "Result": "Correct" if is_correct else "Incorrect",
                    "Explanation": question["explanation"]
                })

            st.session_state.score = score
            st.session_state.results = results
            st.session_state.quiz_submitted = True

    # --------------------------------
    # DISPLAY QUIZ RESULT
    # --------------------------------

    if st.session_state.get("quiz_submitted", False):

        score = st.session_state.score
        total = len(questions)

        percentage = (score / total) * 100

        st.divider()
        st.header("🏆 Quiz Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Questions", total)
        col2.metric("Correct Answers", score)
        col3.metric("Percentage", f"{percentage:.2f}%")

        if percentage >= 80:
            st.success("Excellent performance! 🎉")
        elif percentage >= 50:
            st.info("Good attempt! Keep practising.")
        else:
            st.warning("Keep learning and try again!")

        st.subheader("📋 Answer Review")

        results_df = pd.DataFrame(st.session_state.results)

        st.dataframe(results_df, use_container_width=True)

        # --------------------------------
        # DOWNLOAD QUESTIONS AS CSV
        # --------------------------------

        download_df = pd.DataFrame([
            {
                "Question": question["question"],
                "Option A": question["options"][0],
                "Option B": question["options"][1],
                "Option C": question["options"][2],
                "Option D": question["options"][3],
                "Correct Answer": question["answer"],
                "Explanation": question["explanation"]
            }
            for question in questions
        ])

        csv_data = download_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Questions as CSV",
            data=csv_data,
            file_name="generated_mcq_questions.csv",
            mime="text/csv"
        )

        if st.button("🔄 Retake Quiz"):
            st.session_state.quiz_started = False
            st.session_state.quiz_submitted = False
            st.rerun()
