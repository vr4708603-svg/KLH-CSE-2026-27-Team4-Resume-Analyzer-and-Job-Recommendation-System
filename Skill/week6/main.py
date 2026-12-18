
import json
import csv
import requests
import time
from datetime import datetime

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2"

INPUT_FILE = "golden_set.json"
OUTPUT_FILE = "baseline_results.csv"


def load_golden_set():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def get_llm_answer(question):
    payload = {
        "model": MODEL_NAME,
        "prompt": question,
        "stream": False,
        "options": {"temperature": 0}
    }

    for attempt in range(3):
        try:
            response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=300
            )
            response.raise_for_status()
            answer = response.json()["response"].strip()

            if answer:
                return answer

            raise ValueError("Empty response from Ollama")

        except (requests.RequestException, ValueError) as error:
            print(f"Attempt {attempt + 1} failed: {error}")
            if attempt < 2:
                time.sleep(3)

    raise RuntimeError("Ollama failed after 3 attempts")


def calculate_score(answer, expected_keywords):
    answer_lower = answer.lower()

    matched = [
        keyword for keyword in expected_keywords
        if keyword.lower() in answer_lower
    ]

    missing = [
        keyword for keyword in expected_keywords
        if keyword.lower() not in answer_lower
    ]

    score = (
        len(matched) / len(expected_keywords) * 100
        if expected_keywords else 0
    )

    return round(score, 2), matched, missing


def main():
    questions = load_golden_set()

    # Preserve previous successful results
    previous = {}

    try:
        with open(OUTPUT_FILE, "r", encoding="utf-8-sig") as file:
            for row in csv.DictReader(file):
                if row["Status"] != "ERROR":
                    previous[row["Question_ID"]] = row
    except FileNotFoundError:
        pass

    results = []

    print("Total Questions:", len(questions))
    print("Model:", MODEL_NAME)
    print("Retrying failed questions and preserving successful results.\n")

    for item in questions:
        question_id = item["id"]
        question = item["question"]
        expected_answer = item["expected_answer"]
        keywords = item["keywords"]
        source = item["source"]

        if question_id in previous:
            print(question_id, "- Existing result preserved")
            results.append(previous[question_id])
            continue

        print("\nProcessing:", question_id, "-", question)

        try:
            answer = get_llm_answer(question)
            score, matched, missing = calculate_score(answer, keywords)

            status = "PASS" if score >= 60 else "REVIEW"

            result = {
                "Question_ID": question_id,
                "Question": question,
                "Expected_Answer": expected_answer,
                "LLM_Answer": answer,
                "Matched_Keywords": ", ".join(matched),
                "Missing_Keywords": ", ".join(missing),
                "Score": score,
                "Status": status,
                "Source": source,
                "Model": MODEL_NAME,
                "Release": "v0.1"
            }

            print("Score:", score, "%")
            print("Status:", status)

        except Exception as error:
            print("Error:", error)

            result = {
                "Question_ID": question_id,
                "Question": question,
                "Expected_Answer": expected_answer,
                "LLM_Answer": "",
                "Matched_Keywords": "",
                "Missing_Keywords": "",
                "Score": 0,
                "Status": "ERROR",
                "Source": source,
                "Model": MODEL_NAME,
                "Release": "v0.1"
            }

        results.append(result)

    fieldnames = [
        "Question_ID", "Question", "Expected_Answer",
        "LLM_Answer", "Matched_Keywords", "Missing_Keywords",
        "Score", "Status", "Source", "Model", "Release"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    scores = [
        float(item["Score"]) for item in results
        if item["Status"] != "ERROR"
    ]

    average_score = sum(scores) / len(scores) if scores else 0

    passed = sum(1 for item in results if item["Status"] == "PASS")
    review = sum(1 for item in results if item["Status"] == "REVIEW")
    errors = sum(1 for item in results if item["Status"] == "ERROR")

    print("\n========== BASELINE SUMMARY ==========")
    print("Date:", datetime.now())
    print("Average Score:", round(average_score, 2), "%")
    print("PASS:", passed)
    print("REVIEW:", review)
    print("ERROR:", errors)
    print("Results saved to:", OUTPUT_FILE)
    print("Release: v0.1")
    print("Baseline run completed!")


if __name__ == "__main__":
    main()

