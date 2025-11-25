from typing import TypedDict, List, Dict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
def merge_Dicts(old: dict, new: dict) -> dict:
    """Merge new user profile fields into the old state."""
    if old is None:
        old = {}
    if new is None:
        return old
    return {**old, **new}



def overwrite_result(old: str, new: str) -> str:
    return new or old



def append_list(existing: List, new: List) -> List:
    return existing + new



class TripInfo(TypedDict, total=False):
    dates: str                  # "2025-09-20 to 2025-09-27"
    departure: str              # "New York"
    destination: str             # "Paris" or ["Paris", "Rome"]
    roundTrip: bool
    budget: float               # e.g. 2500.0
    currency: str               # "USD", "PKR", etc.
    travelers: int              # e.g. 2
    interests: List[str]        # ["mountains", "city tours"]
    accommodation: str          # "hotel" | "resort" | "airbnb"
    transportation: str         # "flight" | "train" | "car"
    food_preferences: List[str] # ["halal", "vegan"]
    special_requirements: str   # "wheelchair accessible"
    pace: str                   # "relaxed" | "packed"
    weather_preference: str     # "warm" | "cold" | "mild"


class TransportInfo(TypedDict, total=False):
    provider: str          # "Emirates", "Eurostar", "FlixBus", etc.
    price: str             # "1200 USD" or "150 EUR"
    departure_time: str    # "2025-12-20 08:30"
    arrival_time: str      # "2025-12-20 14:00"
    duration: str          # "6h 30m"
    link: str              # booking link                # booking link


class HotelInfo(TypedDict, total=False):
    HotelName: str                    
    price: str                   
    rating: int                  
    link: str                    


class ActivityInfo(TypedDict, total=False):
    name: str          # "Eiffel Tower Tour"
    category: str      # "Sightseeing", "Adventure", "Museum"
    price: str         # "50 USD"
    duration: str      # "2 hours"
    link: str                     # activity booking link


class State(TypedDict):
    query: Annotated[List[BaseMessage], add_messages]
    userProfile: Annotated[TripInfo,merge_Dicts]
    weather: Annotated[Dict[str, str],merge_Dicts]           # {"destination":..., "dates":..., "forecast":...}
    # results: Annotated[str, overwrite_result]
    transportOptions: Annotated[list,append_list]         # List of flight options
    hotels: Annotated[list,append_list]              # List of hotel options
    activities: Annotated[list,append_list]       # List of activities
    # planner_decision:Annotated[list[str],append_list]
    # planner_reason:Annotated[str,overwrite_result]













# from typing import TypedDict,Dict,List,Annotated
# from langgraph.graph.message import add_messages
# from langchain_core.messages import BaseMessage

# class TripInfo(TypedDict, total=False):
#     dates: str                  # "2025-09-20 to 2025-09-27"
#     departure: str              # "New York"
#     destination: str            # "Paris" or ["Paris", "Rome"]
#     roundTrip:bool
#     budget: float               # e.g. 2500.0
#     currency: str               # "USD", "PKR", etc.
#     travelers: int              # e.g. 2
#     interests: List[str]        # ["mountains", "city tours"]
#     accommodation: str          # "hotel" | "resort" | "airbnb"
#     transportation: str         # "flight" | "train" | "car"
#     food_preferences: List[str] # ["halal", "vegan"]
#     special_requirements: str   # "wheelchair accessible"
#     pace: str                   # "relaxed" | "packed"
#     weather_preference: str     # "warm" | "cold" | "mild"

# class State(TypedDict):
#     query:Annotated[List[BaseMessage],add_messages]
#     userProfile:TripInfo
#     weather:dict
#     isComplete:bool
#     results:str
#     flights:list
#     hotels:list
#     activities:list