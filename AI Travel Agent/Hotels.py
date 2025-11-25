#Hotel Node

from client import tavily_client, llm
from state import State
from pydantic import BaseModel
from typing import List
from BaseClass import BaseClass

class HotelInfoModel(BaseModel):          
    HotelName: str                    
    price: str                   
    rating: int                  
    link: str 

class HotelsList(BaseModel):
    hotels: List[HotelInfoModel]

class Hotels(BaseClass):
    def fetch_hotels_raw(
        self,
        destination: str,
        dates: str,
        travelers: int,
        accommodation: str,
        
    ):
        """Query Hotelscan via Tavily and return raw results."""
        query = f"{accommodation} in {destination} during {dates} for {travelers} travelers"
        response = tavily_client.search(query, max_results=3)
        return response.get("results", [])


    def execute(self,state: State)->dict:
        profile = state.get("userProfile", {}) or {}
        destination = profile.get("destination")
        dates = profile.get("dates")
        travelers = profile.get("travelers", 1)
        accommodation = profile.get("accommodation", "hotel")
    

        if not destination or not dates:
            return state
        raw_results = self.fetch_hotels_raw(destination, dates, travelers, accommodation)
        prompt=f"Here are results from Internet of Hotels available in {destination} Your Task is to get information and Summarize it Information :{raw_results}"
        structuredLLM=llm.with_structured_output(HotelsList)
        result=structuredLLM.invoke(prompt)
        state["hotels"] = result
        return state



# state = {
#     "userProfile": {
#         "destination": "Lahore",
#         "dates": "2025-09-30 to 2025-10-11",
#         "travelers": 2,
#         "accommodation": "hotel",
        
#     }
# }

# hotels=Hotels()
# print(hotels.execute(state=state))

