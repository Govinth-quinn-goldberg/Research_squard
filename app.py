# import streamlit as st

# st.set_page_config(
#     page_title="ResearchSquard",
#     page_icon="🤖",
#     layout="wide"
# )
# st.title("🤖 ResearchSquad")
# st.caption("Your AI-powered Multi-Agent Research Assistant")

# st.divider()

# topic=st.text_area("what do you want to research? ",placeholder="Enter a research topic....",height=100)

# if st.button("Start Research", type="primary"):
#     if topic.strip():
#         st.write("Research started...")
#     else:
#         st.warning("Please enter a research topic.")

import streamlit as st

from agents.research_agent import research_agent
from agents.fact_checker import fact_checker
from agents.writer_agent import writer_agent
from agents.reviewer_agent import reviewer_agent


st.set_page_config(
    page_title="ResearchSquad",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 ResearchSquad")
st.caption("Your AI-powered Multi-Agent Research Assistant")

st.divider()

topic = st.text_area(
    "What do you want to research?",
    placeholder="Enter a research topic...",
    height=100
)

if st.button("Start Research", type="primary"):

    if topic.strip():

        with st.spinner("ResearchSquad is working..."):

            research = research_agent(topic)

            verification = fact_checker(research)

            report = writer_agent(research, verification)

            review = reviewer_agent(report, verification)

        st.success("Research completed!")

        st.subheader("Research Findings")
        st.write(research)

        st.subheader("Fact Checking")
        st.write(verification)

        st.subheader("Final Research Report")
        st.markdown(report)

        st.subheader("Reviewer Feedback")
        st.write(review)

    else:
        st.warning("Please enter a research topic.")
