from .models import *
from rest_framework import serializers

class CreateRecordsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Records
        fields = ["text_record"]


class ShowRecordsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Records
        fields = ["text_record", "created_at"]