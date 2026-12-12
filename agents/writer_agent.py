import ollama
Model="llama3.2:3b"
def writer_agent(research_finding,verification_report):
    prompt=f"""
    You are a professional Research Report Writer.

    Your task is to create a detailed research report
    using the information provided below.

    RESEARCH FINDINGS:
    {research_findings}

    FACT CHECKING RESULTS:
    {verification_results}

    Write the report using this structure:

    1. Title
    2. Introduction
    3. Key Findings
    4. Applications
    5. Advantages
    6. Challenges
    7. Fact Checking Summary
    8. Conclusion
    9. References

    Important instructions:
    - Prioritize claims marked Verified.
    - Clearly identify partially verified claims.
    - Do not present unverified claims as established facts.
    - Exclude contradicted claims or explain the contradiction.
    - Preserve source URLs from the provided information.
    - Do not invent facts, statistics, or references.
    """
    response=ollama.chat(
        model=Model,
        message=[{
            "role":"user","content":"prompt"
        }]
    )
    return response["message"]["content"]