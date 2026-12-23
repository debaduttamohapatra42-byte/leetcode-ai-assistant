
import streamlit as st
from html.parser import HTMLParser

from fetch_problem import fetch_daily_problem

from ai_solver import (
    analyze_problem,
    generate_solution,
    explain_solution,
    clean_code
)

from database import (
    save_solution,
    get_all_solutions,
    get_solution
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LeetCode AI Assistant",
    page_icon="💻",
    layout="wide"
)


# ==========================================
# 2. CLEAN HTML DESCRIPTION
# ==========================================

class ProblemTextParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in ["p", "div", "br", "li", "h1", "h2", "h3"]:
            self.parts.append("\n")

    def handle_data(self, data):
        self.parts.append(data)

    def get_text(self):
        return "".join(self.parts).strip()


def clean_description(html):

    parser = ProblemTextParser()
    parser.feed(html)

    return parser.get_text()


# ==========================================
# 3. SESSION STATE
# ==========================================

if "problem" not in st.session_state:
    st.session_state.problem = None

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "solution" not in st.session_state:
    st.session_state.solution = None

if "explanation" not in st.session_state:
    st.session_state.explanation = None


# ==========================================
# 4. SIDEBAR
# ==========================================

st.sidebar.title("💻 LeetCode AI")

page = st.sidebar.radio(
    "Navigation",
    ["Daily Challenge", "Solution History"]
)


# ==========================================
# 5. DAILY CHALLENGE PAGE
# ==========================================

if page == "Daily Challenge":

    st.title("💻 LeetCode AI Assistant")

    st.write(
        "Your personal AI assistant for solving "
        "LeetCode problems using Python."
    )

    st.divider()

    st.subheader("📅 Daily LeetCode Challenge")

    if st.button("Fetch Today's Problem"):

        with st.spinner("Fetching problem..."):

            try:
                problem = fetch_daily_problem()

                if problem:
                    st.session_state.problem = problem
                    st.session_state.analysis = None
                    st.session_state.solution = None
                    st.session_state.explanation = None

                    st.success("Problem fetched successfully!")

                else:
                    st.error("Could not fetch the problem.")

            except Exception as e:
                st.error(f"Error: {e}")


    # DISPLAY PROBLEM

    if st.session_state.problem:

        problem = st.session_state.problem

        st.subheader(
            f"{problem['id']}. {problem['title']}"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Difficulty", problem["difficulty"])

        with col2:
            st.metric("Problem Date", problem["date"])

        st.markdown(
            f"[Open on LeetCode]({problem['link']})"
        )

        with st.expander("Problem Description", expanded=True):

            st.text(
                clean_description(problem["description"])
            )

        st.divider()


        # GENERATE AI SOLUTION

        if st.button("✨ Generate AI Solution", type="primary"):

            try:

                with st.spinner("AI is solving your problem..."):

                    analysis = analyze_problem(problem)

                    raw_solution = generate_solution(problem)

                    solution = clean_code(raw_solution)

                    explanation = explain_solution(
                        problem,
                        solution
                    )

                    if not solution or solution.startswith(
                        "No solution"
                    ):
                        raise ValueError(
                            "AI did not generate a valid solution."
                        )

                    # SAVE RESULTS IN SESSION STATE

                    st.session_state.analysis = analysis
                    st.session_state.solution = solution
                    st.session_state.explanation = explanation

                    # SAVE RESULTS IN SQLITE

                    save_solution(
                        problem,
                        analysis,
                        solution,
                        explanation
                    )

                st.success(
                    "Solution generated and saved successfully!"
                )

            except Exception as e:

                st.error(f"Generation failed: {e}")


        # DISPLAY ANALYSIS

        if st.session_state.analysis:

            st.divider()

            st.subheader("🧠 AI Problem Analysis")

            st.markdown(st.session_state.analysis)


        # DISPLAY PYTHON SOLUTION

        if st.session_state.solution:

            st.divider()

            st.subheader("🐍 Generated Python Solution")

            st.code(
                st.session_state.solution,
                language="python"
            )

            st.download_button(
                "Download Python Solution",
                data=st.session_state.solution,
                file_name="leetcode_solution.py",
                mime="text/x-python"
            )


        # DISPLAY EXPLANATION

        if st.session_state.explanation:

            st.divider()

            st.subheader("📖 AI Solution Explanation")

            st.markdown(st.session_state.explanation)


# ==========================================
# 6. SOLUTION HISTORY PAGE
# ==========================================

elif page == "Solution History":

    st.title("📚 Solution History")

    st.write(
        "View your previously generated LeetCode solutions."
    )

    records = get_all_solutions()

    if records:

        st.success(
            f"You have saved {len(records)} problem records."
        )

        selected_id = st.selectbox(
            "Select a saved problem",
            options=[record[0] for record in records],
            format_func=lambda sid: next(
                f"{r[1]}. {r[2]} ({r[3]}) - {r[4]}"
                for r in records if r[0] == sid
            )
        )

        if selected_id:

            record = get_solution(selected_id)

            if record:

                st.divider()

                st.subheader(
                    f"{record[1]}. {record[2]}"
                )

                st.write("Difficulty:", record[3])

                st.write("Problem Date:", record[4])

                with st.expander("Problem Description"):
                    st.text(clean_description(record[5]))

                with st.expander("AI Problem Analysis"):
                    st.markdown(record[6])

                st.subheader("🐍 Generated Python Solution")

                st.code(
                    record[7],
                    language="python"
                )

                st.download_button(
                    "Download Saved Solution",
                    data=record[7],
                    file_name=f"leetcode_{record[1]}.py",
                    mime="text/x-python",
                    key=f"download_{selected_id}"
                )

                with st.expander("AI Solution Explanation"):
                    st.markdown(record[8])

    else:

        st.info(
            "No saved solutions yet. "
            "Generate your first solution from Daily Challenge!"
        )


# ==========================================
# 7. FOOTER
# ==========================================

st.sidebar.divider()

st.sidebar.caption(
    "LeetCode AI Assistant | Python + Gemini + SQLite"
)

st.caption(
    "Built with Python, Streamlit, Google Gemini and SQLite."
)
