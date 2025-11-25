#Weather Node



from client import tavily_client, llm
from state import State
from pydantic import BaseModel, Field
from BaseClass import BaseClass
class WeatherInfo(BaseModel):
    destination: str 
    dates: str 
    temperature: str 
    condition: str

class Weather(BaseClass):
    def fetch_weather_raw(self,destination: str, dates: str):
        query = f"What is the Weather forecast in {destination} during {dates} site:weather.com OR site:accuweather.com"
        try:
            resp = tavily_client.search(query, max_results=3)
            return resp.get("results", []) if isinstance(resp, dict) else []
        except Exception:
            return []
        


    def execute(self, state:State):
        profile = state.get("userProfile", {}) or {}
        destination = profile.get("destination")
        dates = profile.get("dates")

        if not destination or not dates:
            return state

        raw_results = self.fetch_weather_raw(destination, dates)
        prompt=f"Here are raw results from Internet of Weather in {destination} Your Task is to get information and Summarize it, and extract the weather of given Destination, Information :{raw_results}"
        structuredLLM=llm.with_structured_output(WeatherInfo)
        result=structuredLLM.invoke(prompt)

        state["weather"] = result
        return state





# test_input_state = {
#     "userProfile": {
#         "destination": "Lahore",
#         "dates": "2025-09-30 to 2025-10-11",
        
#     }
# }


# weather=Weather()
# print(weather.execute(state=test_input_state))

