from rest_framework import serializers
from app.models import *

class DeviceModelSerializer(serializers.ModelSerializer):
    class Meta:
        model=Device
        fields='__all__'

class ReadingModelSerializer(serializers.ModelSerializer):
    class Meta:
        model=Reading
        fields='__all__'