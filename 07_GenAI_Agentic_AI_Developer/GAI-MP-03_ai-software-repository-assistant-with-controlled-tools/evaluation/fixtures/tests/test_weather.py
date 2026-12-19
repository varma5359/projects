from src.weather import forecast_weather

def test_weather_endpoint():
    assert forecast_weather("Hyderabad")["forecast_days"] == 3
