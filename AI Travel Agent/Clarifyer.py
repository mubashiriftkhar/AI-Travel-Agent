from typing import Dict, List
from state import State, TripInfo
from client import llm

def clarifyer(state:State)->State:
    query=state.get("query",[])
    userProfile=state.get("userProfile",{})


    prompt=f"""
    This the Query {query}
    You are a traveling agent, customer wants to you to plan a trip for him or her Analyze the query and fill the customer profile. This is the Customer Profile you have to fill it by asking questions from customer .
    Customer Profile:  {userProfile}
    If Query does not already contains all information then you have to ask questions from user to fill the user Profile. 
    User query does not contain any information then response to user according to query and ask question from him or her.
    """

    structuredLLM = llm.with_structured_output(TripInfo)
    response=structuredLLM.invoke(prompt)
    # Update state with clarification
    state["userProfile"]=response

    return state

def CheckInfo(state:State)->bool:
    userProfile=state.get("userProfile",{})
    
    if any(not value for value in userProfile.values()):
        return False
    return True

