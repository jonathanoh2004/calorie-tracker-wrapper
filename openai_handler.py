import os
from openai import OpenAI
from dotenv import load_dotenv

# Load your API key from .env
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def estimate_calories(meal_description):
    prompt = (
        f"You are a helpful assistant that estimates calories based on meal descriptions.\n"
        f"Meal: {meal_description}\n"
        f"Estimate the total number of calories in this meal (just give a number, no units or explanation)."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        calories_str = response.choices[0].message.content.strip()
        estimated_calories = int(''.join(filter(str.isdigit, calories_str)))
        return estimated_calories

    except Exception as e:
        print("Error estimating calories:", e)
        return None
