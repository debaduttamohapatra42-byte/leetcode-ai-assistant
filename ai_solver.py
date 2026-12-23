
import os
from dotenv import load_dotenv
from google import genai


# ==========================================
# 1. GEMINI API CONFIGURATION
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file!")

client = genai.Client(api_key=api_key)

MODEL = "gemini-2.5-flash"


# ==========================================
# 2. ANALYZE LEETCODE PROBLEM
# ==========================================

def analyze_problem(problem):

    prompt = f"""
    You are an experienced Python programming mentor.

    Analyze this LeetCode problem.

    Title: {problem['title']}
    Difficulty: {problem['difficulty']}

    Description:
    {problem['description']}

    Explain:

    1. What the problem is asking.
    2. The most suitable algorithm.
    3. The logical approach.
    4. Important observations.
    5. Expected time complexity.
    6. Expected space complexity.

    Do not generate code.
    Keep the explanation beginner-friendly.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# ==========================================
# 3. GENERATE PYTHON SOLUTION
# ==========================================

def generate_solution(problem):

    prompt = f"""
    You are an expert Python competitive programmer.

    Solve the following LeetCode problem.

    Title: {problem['title']}
    Difficulty: {problem['difficulty']}

    Description:
    {problem['description']}

    Instructions:

    1. Generate a correct and optimized Python solution.
    2. Use LeetCode class Solution format.
    3. Use the exact required function name and parameters.
    4. Handle the given constraints.
    5. Do not use input() or print().
    6. Include necessary imports if required.
    7. Do not include explanations.
    8. Return only the Python code inside a code block.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# ==========================================
# 4. CLEAN GENERATED PYTHON CODE
# ==========================================

def clean_code(solution):

    if not solution:
        return "No solution was generated."

    solution = solution.strip()

    if solution.startswith("```"):
        lines = solution.splitlines()

        if lines[-1].strip() == "```":
            lines = lines[:-1]

        if lines and lines[0].strip().startswith("```"):
            lines = lines[1:]

        solution = "\n".join(lines)

    return solution.strip()


# ==========================================
# 5. EXPLAIN GENERATED SOLUTION
# ==========================================

def explain_solution(problem, solution):

    prompt = f"""
    You are an experienced Python programming mentor.

    Explain the following LeetCode solution.

    PROBLEM TITLE:
    {problem['title']}

    PROBLEM DESCRIPTION:
    {problem['description']}

    PYTHON SOLUTION:
    {solution}

    Explain these sections:

    1. Algorithm used.
    2. Step-by-step explanation of the code.
    3. Dry run using an example.
    4. Time complexity.
    5. Space complexity.
    6. Important edge cases.

    Make the explanation beginner-friendly.

    IMPORTANT:
    Explain the actual generated code.
    Do not generate another solution.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# ==========================================
# 6. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    sample_problem = {
        "title": "Candy",
        "difficulty": "Hard",

        "description": """
        There are n children standing in a line.

        Each child is assigned a rating value.

        Every child must receive at least one candy.

        Children with a higher rating than their
        neighbors must receive more candies.

        Return the minimum number of candies
        required to distribute to the children.
        """
    }

    try:

        print("\n" + "=" * 55)
        print("          LEETCODE AI ASSISTANT")
        print("=" * 55)

        # PART 1: PROBLEM ANALYSIS

        print("\n===== 1. AI PROBLEM ANALYSIS =====\n")

        analysis = analyze_problem(sample_problem)

        print(analysis)

        # PART 2: PYTHON SOLUTION

        print("\n===== 2. GENERATED PYTHON SOLUTION =====\n")

        solution = generate_solution(sample_problem)

        if solution:

            solution = clean_code(solution)

            print(solution)

        else:

            raise ValueError("AI failed to generate Python code.")

        # PART 3: SOLUTION EXPLANATION

        print("\n===== 3. AI SOLUTION EXPLANATION =====\n")

        explanation = explain_solution(
            sample_problem,
            solution
        )

        print(explanation)

        print("\n" + "=" * 55)
        print("       AI ASSISTANT EXECUTION COMPLETED")
        print("=" * 55)

    except Exception as e:

        print("\nAn error occurred:")
        print(e)
