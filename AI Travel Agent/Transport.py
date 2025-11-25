# transport_node.py



from typing import List, Any, Dict,TypedDict
from client import tavily_client, llm
from state import State
from BaseClass import BaseClass
class TransportInfo(TypedDict, total=False):
    provider: str          
    price: str             
    departure_time: str    
    arrival_time: str      
    duration: str          
    link: str     


class ListTransportInfo(TypedDict):
    transportOptions:List[TransportInfo]  

class Transport(BaseClass):
    def fetch_transport_raw(self,transportation: str, departure: str, destination: str, dates: str, travelers: int = 1, roundTrip: bool = True) -> List[Dict[str, Any]]:
            trip_type = "round trip" if roundTrip else "one way"
            query = f"{trip_type} {transportation} from {departure} to {destination} on {dates} for {travelers}."
            response = tavily_client.search(query, max_results=3)

            if not response or "results" not in response:
                return []

            raw_results = []
            for r in response["results"]:
                raw_results.append({
                    "title": r.get("title", "Unknown Provider"),
                    "snippet": r.get("content", ""),
                    "link": r.get("url", "")
                })
            return raw_results    

    def execute(self, state:State):
        profile = state.get("userProfile", {}) or {}
        departure = profile.get("departure")
        destination = profile.get("destination")
        dates = profile.get("dates")
        travelers = int(profile.get("travelers", 1))
        roundTrip = bool(profile.get("roundTrip", True))
        transportation = profile.get("transportation", "flight")

        if not departure or not destination or not dates:
            return state

        raw_results = self.fetch_transport_raw(transportation, departure, destination, dates, travelers, roundTrip)
        prompt = f"""
        Here are raw results about Available Transport Option for trip in from {departure} to {destination} during {dates}.
        Convert them into a clean structured way according to give scheema:
        provider, price, departure_time, arrival_time, duration, link.
        Results: {raw_results}
        """
        structuredLLM=llm.with_structured_output(ListTransportInfo)
        

        result=structuredLLM.invoke(prompt)

        state["transportOptions"] = result["transportOptions"]
        return state
    
        









            
# test_state= {
#     "query": "Plan me a trip from London to Paris",
#     "userProfile": {
#         "departure": "London",
#         "destination": "Paris",
#         "dates": "2025-12-20 to 2025-12-25",
#         "travelers": 2,
#         "budget": 1000,
#         "currency": "EUR",
#         "transportation": "train",   # change to "flight", "bus", "ferry" to test
#         "accommodation": "Hotel",
#         "food_preferences": ["Vegetarian"]
#     },
#     "results": "",
#     "planner_decision": [],
#     "planner_reason": "",
#     "transportOptions": []  # this will be filled by the node
# }
# transport=Transport()
# print(transport.execute(state=test_state))