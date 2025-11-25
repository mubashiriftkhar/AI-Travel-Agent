#Activites Node


from state import State
from client import tavily_client,llm
from langchain_core.tools import tool
from pydantic import BaseModel
from BaseClass import BaseClass
from typing import List
import re

class ActivityInfoModel(BaseModel):
    name: str          # "Eiffel Tower Tour"
    category: str      # "Sightseeing", "Adventure", "Museum"
    price: str         # "50 USD"
    duration: str      # "2 hours"
    link: str          # booking link


class ListActivities(BaseModel):
    Activities:List[ActivityInfoModel]    

class Activities(BaseClass):
    def fetch_activities_raw(self,destination: str, dates: str, interests: list = None):
        """
        Fetch activities, tours, and attractions for a given destination and dates.
        Uses Tavily search engine to pull from TripAdvisor / GetYourGuide.
        """
        interest_query = ", ".join(interests) if interests else "things to do"
        query = f"Top activities in {destination} during {dates} related to {interest_query} site:tripadvisor.com OR site:getyourguide.com"

        response = tavily_client.search(query, max_results=3)

        if not response or "results" not in response:
            return []

        # Keep raw results simple for LLM
        raw_results = []
        for r in response["results"]:
            raw_results.append({
                "title": r.get("title", "Unknown Activity"),
                "snippet": r.get("content", ""),
                "link": r.get("url", "")
            })

        return raw_results


    def execute(self,state: State):
        profile = state.get("userProfile", {}) or {}
        destination = profile.get("destination")
        dates = profile.get("dates")
        interests = profile.get("interests", [])

        if not destination or not dates:
            return state

        # 1. Get raw activities results
        raw_results = self.fetch_activities_raw(destination, dates, interests)

        # 2. Ask LLM to summarize into structured activities
        prompt = f"""
        Here are raw results about activities in {destination} during {dates}.
        User is interested in {interests}.
        Convert them into a clean structured way according to give scheema:
        name, category, price, duration, link.
        Results: {raw_results}
        """

        structuredLLM = llm.with_structured_output(ListActivities)
        result = structuredLLM.invoke(prompt)
        # 3. Sanitize LLM output before parsing
        try:
            cleaned_output = re.sub(r'[\x00-\x1F]', '', result)
            parsed_result = ListActivities.model_validate_json(cleaned_output)
            state["activities"] = parsed_result
        except Exception as e:
            # fallback: empty list if parsing fails
            state["activities"] = ListActivities(Activities=[])
        # 3. Save into state
        state["activities"] = result.Activities
        return state

# state = {
#     "userProfile": {
#         "destination": "Lahore",
#         "dates": "2025-09-20 to 2025-09-25",
#         "travelers": 2,
#         "interests": ["Any"]
#     },
#     "activities": []
# }
# activities=Activities()
# print(activities.execute(state=state))