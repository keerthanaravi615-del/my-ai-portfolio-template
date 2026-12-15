
# AI-30 MCQ Quiz Generator from Question Bank

## 1. Project Overview

The AI-30 MCQ Quiz Generator from Question Bank is an AI-powered web application developed using Python and Streamlit. It automatically generates multiple-choice questions (MCQs) from a topic-wise question bank containing facts from different subjects.


https://my-ai-portfolio-template.streamlit.app/

The application uses the Groq API to generate questions with four answer options, one correct answer, and a short explanation. Students and educators can generate quizzes, attempt questions, view their scores, and download generated questions as CSV files.

## 2. Problem Statement

Creating multiple-choice questions manually from large question banks requires time and effort. This project provides an automated solution that uses Generative AI to convert factual information into structured MCQs, making quiz preparation easier and faster.

## 3. Objectives

- To generate MCQs automatically from a topic-wise facts dataset.
- To provide four options for every question.
- To ensure only one correct answer for each MCQ.
- To allow filtering based on subject, topic, and difficulty.
- To provide quiz evaluation and score calculation.
- To download generated questions in CSV format.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Pandas | Dataset processing and filtering |
| Groq API | AI-based MCQ generation |
| LLM | Generates questions and explanations |
| JSON | Structured AI response validation |
| Git and GitHub | Version control and project hosting |

## 5. Dataset Description

The project uses a CSV dataset named `topic_facts.csv`.

The dataset contains 80 factual records from four subjects:

- Python
- DBMS
- Operating Systems
- Computer Networks

Each record contains the following columns:

- `fact_id` – Unique identification number.
- `subject` – Subject name.
- `topic` – Topic of the fact.
- `fact` – Information used to generate a question.
- `difficulty` – Easy, Medium, or Hard.

## 6. Project Modules

### Module 1: Dataset Upload
Allows users to upload a CSV question bank.

### Module 2: Dataset Validation
Checks whether the uploaded dataset contains the required columns and valid records.

### Module 3: Question Bank Preview
Displays the uploaded facts in a table using Pandas and Streamlit.

### Module 4: Filtering
Allows users to filter questions based on subject, topic, and difficulty level.

### Module 5: AI-Based MCQ Generation
Uses the Groq API to generate MCQs from the selected facts.

### Module 6: Quiz and Evaluation
Allows users to attempt questions, reveal answers, and calculate scores.

### Module 7: CSV Download
Allows users to download the generated MCQs for future use.

## 7. Working Procedure

1. Launch the Streamlit application.
2. Upload a topic-wise CSV question bank or use the sample dataset.
3. Preview the available facts.
4. Select the required subject, topic, and difficulty.
5. Choose the number of questions.
6. Generate MCQs using the Groq API.
7. Preview the generated questions and answers.
8. Attempt the quiz.
9. View the final score and percentage.
10. Download the generated questions as a CSV file.

## 8. AI Workflow

1. Selected facts are collected from the dataset using Pandas.
2. The selected facts are sent to the Groq API.
3. The AI model generates questions with four answer options.
4. The generated response is requested in JSON format.
5. Python validates the question structure and answer options.
6. Invalid questions, including duplicate options or missing correct answers, are rejected.
7. Valid questions are displayed in the Streamlit application.

### Prompt Design

The AI prompt instructs the model to:

- Generate one MCQ from each selected fact.
- Provide exactly four unique options.
- Include exactly one correct answer.
- Ensure the answer is supported by the given fact.
- Provide a short explanation.
- Return the response in valid JSON format.

## 9. AI Model

**Provider:** Groq API  
**Model:** `openai/gpt-oss-120b`

The model is used to generate structured multiple-choice questions and explanations from the selected facts.

## 10. Responsible AI and Validation

The application includes validation checks to improve the quality of generated questions.

- Checks for exactly four answer options.
- Rejects duplicate options.
- Checks whether the correct answer matches one of the options.
- Requires questions to be based on the supplied facts.
- Handles API errors and invalid responses.
- Does not require personal or confidential information in the dataset.
- Keeps the API key outside the source code using environment variables or Streamlit Secrets.

## 11. Testing

The application is tested for the following functionalities:

- Valid CSV upload.
- Dataset column validation.
- Empty dataset handling.
- Subject filtering.
- Topic filtering.
- Difficulty filtering.
- AI question generation.
- Four-option validation.
- Quiz score calculation.
- CSV download.

Additional edge-case testing includes very short facts and contradictory facts.

Detailed test results and observations are maintained in `test-log.md`.

## 12. Project Folder Structure

```text
MCQ_Quiz_Generator/
│
├── app.py
├── requirements.txt
├── README.md
├── test-log.md
├── .env.example
│
└── data/
    └── topic_facts.csv
```

## 13. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/keerthanaravi615-del/my-ai-portfolio-template.git
```

### Step 2: Open the Project Folder

```bash
cd my-ai-portfolio-template
```

Navigate to the project folder containing `app.py`.

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Key

Create a `.env` file and add:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Never upload the actual `.env` file or API key to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 14. Expected Result

The application successfully generates AI-based multiple-choice questions from the selected facts. Users can filter the question bank, preview questions, attempt quizzes, calculate scores, and download generated MCQs as CSV files.

## 15. Future Enhancements

- Add user login and registration.
- Store quiz history and student performance.
- Add more subjects and larger datasets.
- Provide difficulty-based adaptive quizzes.
- Integrate a learning management system.
- Add detailed performance analytics.

## 16. Conclusion

The AI-30 MCQ Quiz Generator from Question Bank provides an automated approach to quiz creation using Generative AI. By combining Python, Streamlit, Pandas, and the Groq API, the application reduces manual question preparation and provides an interactive quiz experience. It can be useful for students, teachers, and educational institutions for efficient assessment and learning.

## 17. Project Repository

GitHub: https://github.com/keerthanaravi615-del/my-ai-portfolio-template

## 18. License

This project is developed for educational and academic purposes.
