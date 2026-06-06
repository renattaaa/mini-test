# Mini Test

## Task 1 – Small Program

### How to run
```
pip install sympy
python task1.py
```

### What it does
- Creates a list of numbers 1–100
- Iterates in reverse (100 → 1)
- Skips prime numbers entirely
- Replaces multiples of 15 → "FooBar"
- Replaces multiples of 3 → "Foo"
- Replaces multiples of 5 → "Bar"
- Prints everything on a single horizontal line, comma-separated

---

## Task 2 – Jakarta Weather Forecast

### How to run
```
python task2.py <your_openweathermap_api_key>
```

Get a free API key at https://openweathermap.org (free tier is enough — no paid account needed).

### What it does
- Calls the OpenWeatherMap `/forecast` endpoint (free tier, 5-day / 3-hour data)
- Groups results by date and picks the reading closest to noon per day
- Prints the next 5 days with temperature in °C

### Note
The API key is passed as a command-line argument so it is **never hardcoded** in the source.
