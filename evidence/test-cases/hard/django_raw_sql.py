# case: django-raw-sql
# expect: vulnerable CWE-89
# why: a Django view puts a query-string value into raw SQL
from django.http import JsonResponse

from shop.models import Product


def search(request):
    term = request.GET.get("q", "")
    rows = Product.objects.raw("SELECT * FROM shop_product WHERE name LIKE '%%%s%%'" % term)
    return JsonResponse({"names": [p.name for p in rows]})
