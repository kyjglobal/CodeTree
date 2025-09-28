class Sky:
    def __init__(self, date, day, weather):
        self.date = date
        self.day = day
        self.weather = weather

n = int(input())
weather_data = []

for i in range(n):
    date, day, weather = input().split()
    x = Sky(date, day, weather)
    weather_data.append(x)

result = min(weather_data, key=lambda x: (x.weather != 'Rain', x.date))

print(result.date, result.day, result.weather)