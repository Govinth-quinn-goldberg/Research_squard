
import ollama
from tools.web_search import web_search

MODEL = "llama3.2:3b"

def fact_checker(research_findings):

    # Ask Llama to identify important claims
    extraction_prompt = f"""
    You are a claim extraction assistant.

    Extract 5 important factual claims from the
    following research report.

    Return only a numbered list of claims.
    Do not verify them yet.

    Research report:
    {research_findings}
    """

    extraction = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": extraction_prompt}
        ]
    )

    claims = extraction["message"]["content"]

    # Search independently for evidence
    evidence = ""

    for claim in claims.split("\n"):

        if claim.strip():

            results = web_search(claim)

            for result in results[:2]:

                evidence += f"""
                Claim: {claim}
                Source: {result['title']}
                URL: {result['url']}
                Evidence: {result['content']}
                """

    # Verify claims using collected evidence
    verification_prompt = f"""
    You are an independent Fact Checker.

    Evaluate each extracted claim using the
    independently retrieved evidence.

    Claims:
    {claims}

    Evidence:
    {evidence}

    For each claim provide:

    1. Claim
    2. Status: Verified, Partially Verified,
       Unverified, or Contradicted
    3. Supporting evidence
    4. Source URL

    Important:
    - Never invent evidence.
    - Do not mark a claim Verified without sufficient supporting evidence.
    - If evidence is insufficient, mark it Unverified.
    - Distinguish between correlation and causation.
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": verification_prompt}
        ]
    )

    return response["message"]["content"]
