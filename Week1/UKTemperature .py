import requests

def get_uk_temperature(city="London"):
    try:
        # Your OpenWeatherMap API key
        api_key = "47f55ae1f292043146c3c8793c58fa36"  # Replace with your API key
        # URL for the OpenWeatherMap API
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

        # Make a request to the API
        response = requests.get(url)
        data = response.json()

        # Check for errors
        if data["cod"] != 200:
            return f"Error: {data['message']}"

        # Extract temperature
        temperature = data["main"]["temp"]
        weather_description = data["weather"][0]["description"]
        return f"The current temperature in {city} is {temperature}°C with {weather_description}."
    except Exception as e:
        return f"Error fetching temperature: {e}"

# Example usage
city = "London"  # You can change this to any UK city
print(get_uk_temperature(city))

