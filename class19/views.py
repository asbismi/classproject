from django.http import JsonResponse

def product_list(request):
    products = [
        {
            "name": "Laptop",
            "price": 1200,
            "category": "Electronics"
        },
        {
            "name": "T-Shirt",
            "price": 25,
            "category": "Clothing"
        },
        {
            "name": "Coffee Mug",
            "price": 10,
            "category": "Home & Kitchen"
        }
    ]

    return JsonResponse(products, safe=False)
