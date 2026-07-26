class Forecast():
    def __init__(self, date, day, weather):
        self.date = date
        self.day = day
        self.weather = weather

n = int(input())
ans = Forecast("9999-99-99", "", "")

for i in range(n):
    date, day, weather = input().split()

    f = Forecast(date, day, weather)
    if weather == "Rain":
        if f.date < ans.date:
            ans = f

print(ans.date, ans.day, ans.weather)