from langchain_core.messages import HumanMessage
import asyncio
from BaseClass import BaseClass
from Weather import Weather
from Transport import Transport
from Activities import Activities
from Hotels import Hotels
from state import State
from SummarizeTravel import results
import multiprocessing


class Orchestrator(BaseClass):
    def __init__(self):
        self.pipeline = [Weather(), Transport(), Activities(), Hotels()]

    def execute(self, state: dict):

        for node in self.pipeline:
            node.execute(state)
            print(f"Running {node.__name__}")
        return state


def main():
    sample_trip_state = {
        "query": [HumanMessage(content="Plan me a family trip to Paris for 5 days in December.")],
        "userProfile": {
            "departure": "London",
            "destination": "Paris",
            "travelers": 4,
            "dates": "2025-12-20 to 2025-12-25",
            "roundTrip": True,
            "budget": 50000.0,
            "currency": "EUR",
            "interests": ["Museums", "City Tours", "Food"],
            "accommodation": "Hotel",
            "transportation": "Plane",
            "food_preferences": ["Halal", "Vegetarian"],
            "special_requirements": "Wheelchair accessible",
            "pace": "relaxed",
            "weather_preference": "cold",
        },
        "weather": {},
        "transportOptions": [],
        "hotels": [],
        "activities": [],
        "results": ""
    }

    orch = Orchestrator()
    final_state = orch.execute(state=sample_trip_state)

    # output = asyncio.run(results(final_state))
    # print(output)

    for key, val in final_state.items():
        print(f"{key} : {val}")


if __name__ == "__main__":
    multiprocessing.freeze_support()  # required on Windows
    main()
