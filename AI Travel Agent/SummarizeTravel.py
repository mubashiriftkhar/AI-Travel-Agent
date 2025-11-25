from state import State
from client import llm
from langchain_core.messages import HumanMessage
import streamlit as st



async def results(state: State):
    query=state['query']
    prompt=f"""
This the the User Query:{query}
and these are the Results from different tools in Json Format:
User Profile: {state['userProfile']}
Weather Tool: {state["weather"]}
Hotel Tool: {state["hotels"]}
Transport Tool: {state["transportOptions"]}
Activities Tool: {state["activities"]}
Your task is to combine the all results and summarize according budget, interset and whole user profile the results and Plan a best Trip fro user according to query.
Create Proper Plan which contain all things from provided json infromation If something is missing then you can skip it.
Add resources or links if available.
"""
    # placeholder = st.empty()
    # final_text = ""
    async for chunk in llm.astream([HumanMessage(content=prompt)]):
        if chunk.content:
            print(chunk.content)
            # final_text += chunk.content
            # placeholder.markdown(final_text)  # update UI in real-time

    # return final_text
   