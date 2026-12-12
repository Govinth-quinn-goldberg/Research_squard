# import ollama;
# Model="llama3.2:3b";
# response=ollama.chat(
#     model=Model,
#     messages=[{
#         "role":"user",
#         "content":"Explain what an AI agent is in 3 simple sentences."
#     }]
# )
# print(response["message"]["content"])

from agents.research_agent import research_agent
from agents.fact_checker import fact_checker
from agents.writer_agent import writer_agent
from agents.reviewer_agent import reviewer_agent

topic = input("Enter a research topic: ")

print("\nRESEARCH AGENT\n")
research = research_agent(topic)
print(research)

print("\nFACT CHECKER\n")
verification = fact_checker(research)
print(verification)

print("\nWRITER AGENT \n")
report=writer_agent(research,verification)
print(report)

print("\nREVIEWER AGENT\n")
review=reviewer_agent(report,verification)
print(review)
