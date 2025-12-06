from rest_framework import serializers
from .models import *


class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menu
        fields = '__all__'


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = '__all__'



class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'



class OrderHistorySerializer(serializers.ModelSerializer):
    item_name = serializers.CharField(source='item.item_name')
    price = serializers.DecimalField(source='item.price', max_digits=10, decimal_places=2)
    size = serializers.CharField(source='item.size')
    total =  serializers.SerializerMethodField()


    def get_total(self, obj):
        return obj.quantity * obj.item.price
    

    class Meta:
        model = OrderHistory
        fields = ['item_name','size', 'price', 'quantity', 'total']

    
class PaymentSerializer(serializers.ModelSerializer):
    total_amount = serializers.SerializerMethodField()
    total_to_be_paid = serializers.SerializerMethodField()

    def get_total_amount(self, obj):
        order_history = obj.orders.order_histories.all()
        order_total = sum(item['total'] for item in OrderHistorySerializer(order_history, many=True).data)
        return order_total
    
    def get_total_to_be_paid(self, obj):
        return self.get_total_amount(obj) + obj.tips - obj.discount

    class Meta:
        model = Payment
        fields = ['total_amount', 'tips', 'discount', 'total_to_be_paid', 'total_paid', 'payment_type', 'payment_status']



class FullOrderSerializer(serializers.ModelSerializer):
    items = serializers.SerializerMethodField()
    payment = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['order', 'order_date', 'order_status', 'items', 'payment']
    

    def get_items(self, obj):
        orderhistory = obj.order_histories.all()
        return OrderHistorySerializer(orderhistory, many=True).data
    

    def get_payment(self, obj):
        payment = Payment.objects.filter(orders=obj).first()
        if payment:
            return PaymentSerializer(payment).data
        return None