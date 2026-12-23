# 💻 LeetCode AI Assistant

An AI-powered Python application that fetches LeetCode Daily Challenges, generates optimized Python solutions, explains algorithms, and maintains a history of solved problems using SQLite.

## 🚀 Overview

LeetCode AI Assistant is a personal coding companion built using Python, Google Gemini AI, and Streamlit.

The application automates the problem-understanding and solution-generation workflow. Instead of manually copying a LeetCode question into an AI chatbot, users can fetch the Daily Challenge directly and receive an AI-generated solution with a detailed explanation.

## ✨ Features

- **Daily Problem Fetching:** Retrieves the current LeetCode Daily Challenge.
- **AI Problem Analysis:** Understands the problem and identifies suitable algorithms.
- **Python Code Generation:** Generates Python solutions in LeetCode-compatible format.
- **AI-Powered Explanation:** Provides step-by-step explanations, dry runs, and complexity analysis.
- **Interactive Dashboard:** Provides a simple and user-friendly Streamlit interface.
- **Solution History:** Saves previously generated solutions using SQLite.
- **Download Solutions:** Allows users to download generated Python code.
- **Persistent Storage:** Stores problem descriptions, solutions, and explanations for future reference.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | AI-powered analysis and code generation |
| Streamlit | Interactive web application |
| SQLite | Database and solution history |
| Requests | Fetching LeetCode problem data |
| Python-dotenv | Environment variable management |
| HTML Parser | Cleaning problem descriptions |

## 📁 Project Structure

```text
leetcode_ai_assistant/
│
├── app.py                  # Streamlit dashboard
├── ai_solver.py            # Gemini AI integration
├── fetch_problem.py        # Daily problem retrieval
├── database.py             # SQLite database operations
│
├── requirements.txt        # Project dependencies
├── .env                    # API key configuration
├── .gitignore              # Files excluded from Git
├── README.md               # Project documentation
│
└── leetcode_history.db     # Generated SQLite database
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd leetcode_ai_assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your actual API key.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🖥️ Application Workflow

1. Open the LeetCode AI Assistant dashboard.
2. Fetch the current Daily Challenge.
3. View the problem description and difficulty.
4. Generate an AI-powered problem analysis.
5. Generate an optimized Python solution.
6. Read the detailed solution explanation.
7. Download the generated code.
8. Revisit previously generated solutions through Solution History.

## 🗄️ Database

The application uses SQLite to maintain a history of generated solutions.

The database stores:

- Problem ID
- Problem title
- Difficulty
- Problem date
- Problem description
- AI analysis
- Generated Python solution
- AI explanation

## 🔐 Environment Variables

The Gemini API key is stored in a `.env` file rather than being hardcoded into the source code.

Never upload your actual API key or private credentials to GitHub.

## ⚠️ Limitations

- LeetCode's Daily Challenge retrieval uses an undocumented GraphQL endpoint, which may change.
- AI-generated solutions may contain logical errors and should be tested before submission.
- Gemini API usage is subject to model availability, rate limits, and applicable pricing.
- The application generates and explains solutions but does not automatically submit them to LeetCode.

## 🔮 Future Improvements

- Automated test-case generation.
- Solution validation and execution.
- Support for C++ and Java.
- Algorithm and topic classification.
- Advanced solution optimization.
- User authentication and personalized progress tracking.
- Weekly and monthly coding statistics.

## 👨‍💻 Author

**Debadutta Mohapatra**

B.Tech Computer Science Engineering | AI & ML

## ⭐ Acknowledgements

- [LeetCode](https://leetcode.com/) for coding challenges.
- [Google Gemini](https://ai.google.dev/) for AI capabilities.
- [Streamlit](https://streamlit.io/) for the interactive dashboard.

---

If you find this project useful, consider giving the repository a ⭐ on GitHub!

**Built with Python, AI, and curiosity.**