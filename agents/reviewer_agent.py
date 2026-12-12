
import ollama

MODEL = "llama3.2:3b"


def reviewer_agent(report, verification_results):

    prompt = f"""
    You are an independent Research Report Reviewer.

    Review the following research report.

    REPORT:
    {report}

    FACT CHECKING RESULTS:
    {verification_results}

    Evaluate the report based on:

    1. Factual accuracy
    2. Completeness
    3. Clarity and readability
    4. Source quality and references
    5. Consistency with fact-checking results

    Provide your review in this structure:

    Overall Quality: Good / Needs Improvement

    Strengths:
    - List the report's strengths.

    Issues:
    - Identify missing information, unsupported claims,
      contradictions, or unclear explanations.

    Suggested Improvements:
    - Recommend specific improvements.

    Important:
    - Do not invent facts or sources.
    - Do not approve unsupported claims.
    - Be critical and objective.
    - Do not rewrite the entire report.
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]
