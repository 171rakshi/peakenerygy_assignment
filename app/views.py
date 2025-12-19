from django.shortcuts import render
#Create your Views here
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from app.models import *
from app.serializers import *


class DeviceCrud(ViewSet):

    def list(self, request):
        devices = Device.objects.all()
        serializer = DeviceModelSerializer(devices, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk):
        device = Device.objects.get(pk=pk)
        serializer = DeviceModelSerializer(device)
        return Response(serializer.data)

    def create(self, request):
        serializer = DeviceModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'created': 'Device added'})
        return Response(serializer.errors)

    def update(self, request, pk):
        device = Device.objects.get(pk=pk)
        serializer = DeviceModelSerializer(device, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'updated': 'Device updated'})
        return Response(serializer.errors)

    def partial_update(self, request, pk):
        device = Device.objects.get(pk=pk)
        serializer = DeviceModelSerializer(device, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'updated': 'Device partially updated'})
        return Response(serializer.errors)

    def destroy(self, request, pk):
        Device.objects.get(pk=pk).delete()
        return Response({'deleted': 'Device deleted'})



class ReadingCrud(ViewSet):

    def list(self, request):
        readings = Reading.objects.all()
        serializer = ReadingModelSerializer(readings, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk):
        reading = Reading.objects.get(pk=pk)
        serializer = ReadingModelSerializer(reading)
        return Response(serializer.data)

    def create(self, request):
        serializer = ReadingModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'created': 'Reading added'})
        return Response(serializer.errors)

    def update(self, request, pk):
        reading = Reading.objects.get(pk=pk)
        serializer = ReadingModelSerializer(reading, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'updated': 'Reading updated'})
        return Response(serializer.errors)

    def partial_update(self, request, pk):
        reading = Reading.objects.get(pk=pk)
        serializer = ReadingModelSerializer(reading, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'updated': 'Reading partially updated'})
        return Response(serializer.errors)

    def destroy(self, request, pk):
        Reading.objects.get(pk=pk).delete()
        return Response({'deleted': 'Reading deleted'})
