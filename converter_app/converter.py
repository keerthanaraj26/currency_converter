import requests

# Optional: fallback static rates in case API fails
STATIC_RATES = {
    "USD": 90.20,
    "EUR": 105,
    "AUD": 60.30,
    "CAD": 67.50,
    "JPY": 57.77,
    "KWD": 280,
    "BHD": 230,
    "OMR": 230,
    "INR": 1
}

# API_KEY = "1e02d9##############47f4ae8767b"
# BASE_URL = f"https://v6.exchangerate-api.com/v6/1e#######02d9a77b/latest/USD"

# response = requests.get(BASE_URL)
# data = response.json()
# print(data, "dataaa")

def get_live_rates():
    try:
        response = requests.get(BASE_URL)
        data = response.json()
        if data['result'] == 'success':
            return data['conversion_rates']
        else:
            print("API error, using static rates")
            return STATIC_RATES
    except Exception as e:
        print("Error fetching live rates:", e)
        return STATIC_RATES

def convert_currency(amount, from_curr, to_curr):
    rates = get_live_rates()  # fetch live rates

    if from_curr not in rates or to_curr not in rates:
        raise ValueError("Invalid currency")

    converted_amount = amount * (rates[to_curr] / rates[from_curr])
    return round(converted_amount, 2)
