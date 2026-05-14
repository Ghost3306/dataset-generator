import indian_names
import random
import uuid
import random
from datetime import datetime, timedelta
import pandas as pd
import random
import os
import json
import random
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.0-flash")

def gen_person_name(val_len:int):
    arr = []
    for i in range(val_len):
        arr.append(indian_names.get_full_name())
    return arr

def gen_age(val_len:int,min:int,max:int):
    arr=[]
    for i in range(val_len):
        arr.append(random.randrange(min,max))
    return arr


def gen_uuid(val_len):
    arr =set()
    for i in range(val_len):
        arr.add(str(uuid.uuid4()))
    return list(arr)



def generate_random_dates(val_len, start_year=2020, end_year=2025):

    arr = []

    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)

    days_between = (end_date - start_date).days

    for _ in range(val_len):

        random_days = random.randint(0, days_between)

        random_date = start_date + timedelta(days=random_days)

        arr.append(
            f"{random_date.year}-{random_date.month}-{random_date.day}"
        )

    return arr


def generate_random_times(val_len):

    arr = []

    for _ in range(val_len):

        hour = random.randint(0, 23)

        minute = random.randint(0, 59)

        arr.append(f"{hour}:{minute:02d}")

    return arr

def generate_random_datetimes(val_len,start_year=2020,end_year=2025):

    arr = []

    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)

    total_seconds = int(
        (end_date - start_date).total_seconds()
    )

    for _ in range(val_len):

        random_seconds = random.randint(0, total_seconds)

        random_datetime = (
            start_date + timedelta(seconds=random_seconds)
        )

        arr.append(
            f"{random_datetime.year}-"
            f"{random_datetime.month}-"
            f"{random_datetime.day} "
            f"{random_datetime.hour}:"
            f"{random_datetime.minute:02d}"
        )

    return arr




import os
import json
import google.generativeai as genai

from dotenv import load_dotenv




def generate_live_values(val_len, prompt):

    final_prompt = f"""
        {prompt}

        Rules:
        - Return ONLY valid JSON array
        - No markdown
        - No explanation
        - Array size should be around {val_len}
        - Data should contain real-world values
        - Example format:
        ["Mumbai", "Pune", "Delhi"]
        """

    try:

        response = model.generate_content(final_prompt)

        text = response.text.strip()

        values = json.loads(text)

        if isinstance(values, list):
            return values

        return []

    except json.JSONDecodeError as e:

        print("JSON Parse Error:", e)
        return []

    except Exception as e:

        print("Gemini Error:", e)
        return []


# Example Usage


# Example Usage


# print(generate_random_times(10))
# print(generate_random_datetimes(10,2015,2020))
# print(gen_person_name(10))
# print(gen_age(10,18,65))
# print(gen_uuid(10))
# print(generate_random_dates(10,2003,2025))
print(generate_live_values(10,"list of blood groups"))
