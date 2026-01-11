
from django.shortcuts import render
from django.http import JsonResponse
from .converter import convert_currency
import json
from django.views.decorators.csrf import csrf_exempt

def index(request):
    return render(request, 'index.html')

@csrf_exempt
def convert_currency_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            amount = float(data.get("amount", 0))
            from_currency = data.get("from_currency")
            to_currency = data.get("to_currency")

            converted = convert_currency(amount, from_currency, to_currency)
            print(converted, "converted")
            return JsonResponse({"converted_amount": converted})
        except ValueError as e:
            return JsonResponse({"error": str(e)}, status=400)
        except Exception as e:
            return JsonResponse({"error": "Invalid request"}, status=400)
    return JsonResponse({"error": "POST request required"}, status=400)
