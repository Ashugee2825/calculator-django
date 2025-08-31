from django.shortcuts import render
from django.http import HttpResponse    

def index(request):
    return render(request, "calci/index.html")

def calculator(request):
    if request.method == "POST":
        num1 = request.POST.get("num1", 0)
        num2 = request.POST.get("num2", 0)
        operation = request.POST.get("operation", "ADD")

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return HttpResponse("Invalid input")

        if operation == "ADD":
            result = num1 + num2
        elif operation == "SUBTRACT":
            result = num1 - num2
        elif operation == "MUL":
            result = num1 * num2
        elif operation == "DIV":
            if num2 != 0:
                result = num1 / num2
            else:
                return HttpResponse("Division by zero error")

        return HttpResponse(f"Result: {result}")

    return render(request, "calci/index.html")