import requests
import os
from dotenv import load_dotenv

load_dotenv()
USDA_API_KEY = os.getenv("USDA_API_KEY")

SEARCH_URL = "https://api.nal.usda.gov/fdc/v1/foods/search"

def search_usda_food(query):
    params = {
        "api_key": USDA_API_KEY,
        "query": query,
        "pageSize": 1,  # top result only
        "requireAllWords": False
    }

    try:
        response = requests.get(SEARCH_URL, params=params)
        data = response.json()

        if not data["foods"]:
            print("No foods found.")
            return None

        food = data["foods"][0]
        name = food["description"]
        nutrients = food.get("foodNutrients", [])

        calories = None
        for nutrient in nutrients:
            if nutrient.get("nutrientName") == "Energy":
                calories = nutrient.get("value")
                break

        return {
            "name": name,
            "calories": calories
        }

    except Exception as e:
        print("USDA lookup failed:", e)
        return None
