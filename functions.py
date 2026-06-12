import requests
import datetime
import csv
import os
from PIL import Image, ImageDraw
from dotenv import load_dotenv

load_dotenv()

def connect_api():
    """ This function connects to the NASA daily astronomy image API.
    It returns 3 variables; Explanation, Title & Image URL"""

    api_key = os.getenv("API_KEY")
    nasa_url = f'https://api.nasa.gov/planetary/apod?api_key={api_key}'

    # Connect to the NASA api to get the details of today's astronomy image.
    print("Connecting to NASA API...")
    response = requests.get(nasa_url)
    print("Connected to NASA API.")

    api_content = response.json()
    # Extracting title and description
    title = api_content["title"]
    explanation = api_content["explanation"]

    # Extracting URL for the image from the content
    if api_content["media_type"] == "image":
        image_url = f'{api_content["hdurl"]}'
    else:
        image_url = None
    return title, explanation, image_url

def get_data():

    title, explanation, image_url = connect_api()

    # Downloading image data
    if image_url != None:
        print("Downloading image...")
        image_response = requests.get(image_url)
        print("Image downloaded.")

        with open("image_today.jpg", 'wb') as f:
            f.write(image_response.content)
    else:
        img = Image.new("RGB", (800, 400), color="white")
        draw = ImageDraw.Draw(img)
        text = "No Image Available Today!"
        draw.text((50,150), text, fill="lightblue")
        img.save("image_today.jpg")

    if not os.path.exists('data.csv'):
        with open("data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "title", "explanation"])

    with open("data.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.date.today(),title, explanation])

def sync_data():
    try:
        last_refresh = ""
        with open('data.csv','r', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            for row in reader:
                current_date = datetime.datetime.strptime(row["date"], "%Y-%m-%d").date()

                if last_refresh == "" or current_date > last_refresh:
                    last_refresh = current_date

    except FileNotFoundError:
        last_refresh = ''

    if last_refresh != datetime.date.today():
        get_data()

    with open("data.csv", "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    last_row = rows[-1]
    title = last_row["title"]
    explanation = last_row["explanation"]
    return title, explanation

if __name__ == "__main__":
    get_data()