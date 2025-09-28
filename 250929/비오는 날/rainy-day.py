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

    if weather_data[i].weather == 'Rain':
        print(f"{weather_data[i].date} {weather_data[i].day} {weather_data[i].weather}")
        break