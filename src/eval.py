import json
from pathlib import Path

from src.llm import LLM
from src.search_songs import (
    extract_themes_with_ai,
    load_available_themes
)


PROJECT_ROOT = Path(__file__).parent.parent

EVAL_FILE = PROJECT_ROOT / "data" / "eval_cases.json"


def load_eval_cases():
    return json.loads(
        EVAL_FILE.read_text(encoding="utf-8")
    )


def calculate_metrics(expected, actual):
    expected_set = set(expected)
    actual_set = set(actual)

    true_positive = len(
        expected_set.intersection(actual_set)
    )

    precision = (
        true_positive / len(actual_set)
        if actual_set
        else 0
    )

    recall = (
        true_positive / len(expected_set)
        if expected_set
        else 0
    )

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall > 0
        else 0
    )

    return precision, recall, f1


def run_eval():

    cases = load_eval_cases()

    llm = LLM(provider="openai")

    # Load Sonara's controlled theme vocabulary
    available_themes = load_available_themes()

    total_precision = 0
    total_recall = 0
    total_f1 = 0

    print()
    print("Sonara Evaluation")
    print("=" * 50)

    print(
        f"Available themes: {len(available_themes)}"
    )

    for index, case in enumerate(cases, start=1):

        request = case["request"]

        expected = [
            theme.lower().strip()
            for theme in case["expected_themes"]
        ]

        print()
        print(f"Test {index}: {request}")

        actual = extract_themes_with_ai(
            request,
            llm,
            available_themes
        )

        precision, recall, f1 = calculate_metrics(
            expected,
            actual
        )

        total_precision += precision
        total_recall += recall
        total_f1 += f1

        print(f"Expected:  {expected}")
        print(f"Actual:    {actual}")
        print(f"Precision: {precision:.2%}")
        print(f"Recall:    {recall:.2%}")
        print(f"F1:        {f1:.2%}")

    count = len(cases)

    print()
    print("=" * 50)
    print("Overall Results")
    print("=" * 50)

    print(
        f"Theme Precision: {total_precision / count:.2%}"
    )

    print(
        f"Theme Recall:    {total_recall / count:.2%}"
    )

    print(
        f"Theme F1:        {total_f1 / count:.2%}"
    )

    print()


if __name__ == "__main__":
    run_eval()