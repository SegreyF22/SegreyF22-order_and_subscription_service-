import telebot
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Order
from .serializers import OrderSerializers
from .tasks import send_order_message

# bot = telebot.TeleBot('8083153363:AAFLITTlPQayAY98yx724nxKaGu1844dx4A')
bot = telebot.TeleBot('8083153363:AAHCOwUVlTl0QEoJ48N5OIJwk5Xylif7-JY')


class OrderViewSet(ModelViewSet):
    serializer_class = OrderSerializers
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.all()

    def perform_create(self, serializer):
        # serializer.save(user=self.request.user)
        # bot.send_message(self.request.user.telegram_id, f'Вам пришел новый заказ!')
        serializer.save(user=self.request.user)
        send_order_message.delay(self.request.user.telegram_id, f'Вам пришел новый заказ!')


# from rest_framework.viewsets import ModelViewSet
# from rest_framework.permissions import IsAuthenticated
# from .models import Order
# from .serializers import OrderSerializers
# import os
# import requests
#
#
# class OrderViewSet(ModelViewSet):
#     queryset = Order.objects.all()
#     serializer_class = OrderSerializers
#     permission_classes = [IsAuthenticated]
#
#     def get_queryset(self):
#         # return Order.objects.filter(user=self.request.user)
#         return Order.objects.all()
#
#     def perform_create(self, serializer):
#         order = serializer.save(user=self.request.user)
#         self.notify_telegram(self.request.user)
#
#     def notify_telegram(self, user):
#         if user.telegram_id:
#             # requests.post(f"https://api.telegram.org/bot{os.environ['TELEGRAM_TOKEN']}/sendMessage",
#             requests.post(f"https://api.telegram.org/bot{str('8083153363:AAFLITTlPQayAY98yx724nxKaGu1844dx4A')}/sendMessage",
#                 data={
#                     "chat_id": user.telegram_id,
#                     "text": f"Вам пришёл новый заказ!"
#                 })