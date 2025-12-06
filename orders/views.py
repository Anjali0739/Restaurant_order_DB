from django.http import JsonResponse
from rest_framework.decorators import api_view
from .models import Order
from .Serializers import FullOrderSerializer


@api_view(['GET'])
def orderdetails(request):
    orders = Order.objects.all().order_by('order')
    serializer = FullOrderSerializer(orders, many=True)
    return JsonResponse({"orders": serializer.data})