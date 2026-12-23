
import requests

URL = "https://leetcode.com/graphql"

QUERY = """
query questionOfToday {
    activeDailyCodingChallengeQuestion {
        date
        link
        question {
            questionFrontendId
            title
            titleSlug
            difficulty
            content
        }
    }
}
"""


def fetch_daily_problem():

    try:
        response = requests.post(
            URL,
            json={"query": QUERY},
            headers={"Content-Type": "application/json"},
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        if "errors" in data:
            raise ValueError(data["errors"])

        daily = data["data"]["activeDailyCodingChallengeQuestion"]
        question = daily["question"]

        problem = {
            "date": daily["date"],
            "id": question["questionFrontendId"],
            "title": question["title"],
            "difficulty": question["difficulty"],
            "link": "https://leetcode.com" + daily["link"],
            "description": question["content"]
        }

        return problem

    except Exception as e:
        print("Error fetching problem:", e)
        return None


if __name__ == "__main__":

    problem = fetch_daily_problem()

    if problem:
        print("\n===== DAILY LEETCODE PROBLEM =====")
        print("Date:", problem["date"])
        print("ID:", problem["id"])
        print("Title:", problem["title"])
        print("Difficulty:", problem["difficulty"])
        print("Link:", problem["link"])
        print("\nDescription:")
        print(problem["description"])
