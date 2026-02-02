import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
API_KEY = "74c96f989bd98f815a01b871561b9019"
CITY = "London"
url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
response = requests.get(url)
data = response.json()
weather = {
    "Temperature": data["main"]["temp"],
    "Feels Like": data["main"]["feels_like"],
    "Min Temp": data["main"]["temp_min"],
    "Max Temp": data["main"]["temp_max"],
    "Humidity": data["main"]["humidity"],
    "Pressure": data["main"]["pressure"]
}
df = pd.DataFrame(list(weather.items()), columns=["Parameter", "Value"])
print(df)
sns.set(style="whitegrid")
plt.figure(figsize=(10, 6))
sns.barplot(x="Parameter", y="Value", data=df, palette="coolwarm")
plt.title(f"Weather Dashboard - {CITY}")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

