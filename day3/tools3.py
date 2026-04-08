import requests

def calculator(expression):
    try:
        result = eval(expression)
        return f"Result: {result}"
    except:
        return "Invalid calculation"

# PASTE YOUR KEY HERE
WEATHER_API_KEY = "d7036cb06222e4945fea09be18d4d177"

def get_weather(city="unknown"):
    if city.lower() in ["unknown", "your area"]:
        return "Please specify a city name."
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()
        if response.status_code == 200:
            description = data["weather"][0]["description"].capitalize()
            temp = data["main"]["temp"]
            return f"Weather in {city}: {description}, {temp}°C"
        else:
            return f"Error: {data.get('message', 'City not found')}"
    except:
        return "API Connection failed."

def summarize_text(text):
    # Improved: Removes common filler words if they appear at the start
    clean_text = text.lower().replace("can you", "").replace("summarize this", "").replace("summarize", "").strip()
    words = clean_text.split()
    if len(words) <= 5:
        return clean_text.capitalize()
    return " ".join(words[:5]).capitalize() + "..."