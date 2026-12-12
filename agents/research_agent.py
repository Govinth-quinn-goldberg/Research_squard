# import ollama
# Model="llama3.2:3b"
# def research_agent(topic):
#     prompt=f"""
#     Your are a top-tier AI research Agent.
#     Your task is to research the following topic:
#     {topic}
#     provide details about:
#     1. Introduction
#     2. Important facts
#     3. Applications
#     4. Advantages
#     5. Challenges and limitation
#     be clear provide the source of the information and organize your findings.
#     do not invent sources or statistics.
#     """
#     response=ollama.chat(
#         model=Model,
#         messages=[{
#             "role":"user","content":prompt
#         }]
#     )
#     return response["message"]["content"]
    
import ollama
from tools.web_search import web_search

Model="llama3.2:3b"
def research_agent(topic):
    results =web_search(topic)
    research_data =""
    for result in results:
        research_data +=f"""
        Title:{result['title']}
        URL:{result['url']}
        Content:{result['content']}
        """
    prompt=f"""
    You are an Ai research agent,
    Research topic: {topic}
    use the following internet research: {research_data}
    Prepare structured findings containing:
    1. Introduction
    2. Important facts
    3. Applications
    4. Advantages
    5. Challenges
    Use only supported information.
    Include relevant source URLs.
    Do not invent facts or sources.
    """
    response=ollama.chat(
        model=Model,
        messages=[{
            "role":"user","content":prompt
        }]
    )
    return response["message"]["content"]
        
        
        