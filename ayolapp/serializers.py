from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from .models import Ishchi, Ishberuvchi


class WorkersSerializers(serializers.ModelSerializer):

    class Meta:
        model = Ishchi
        fields = ('id', 'ism', 'yosh', 'manzil', 'telefon', 'tajriba', 'mutaxassislik', 'maosh_kutilmoqda', 'ish_vaqti', 'qoshimcha_malumot')


class EmployersSerializers(serializers.ModelSerializer):

    class Meta:
        model = Ishberuvchi
        fields = ('id', 'sarlavha', 'manzil', 'tajriba', 'talablar', 'vazifalar', 'maosh', 'ish_vaqti', 'aloqa')


    # def validate(self, data):
    #     title = data.get('sarlavha', None)
    #     if not title.isalpha():
    #         raise ValidationError(
    #             {
    #                 'status': False,
    #                 'message': 'Iltimos raqam emas harf kiriting '
    #             }
    #         )
