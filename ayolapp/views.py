from rest_framework.viewsets import ModelViewSet

from .models import Ishberuvchi, Ishchi
from .serializers import WorkersSerializers, EmployersSerializers
from rest_framework import generics


# Workers Apies
class WorkersListApi(generics.ListAPIView):  # faqat GET (list)
    queryset = Ishchi.objects.all()
    serializer_class = WorkersSerializers

class WorkersCreateApiView(generics.CreateAPIView):  # faqat POST
    queryset = Ishchi.objects.all()
    serializer_class = WorkersSerializers

class WorkersDetailApiView(generics.RetrieveAPIView):  # faqat GET (detail)
    queryset = Ishchi.objects.all()
    serializer_class = WorkersSerializers

class WorkersUpdateApiView(generics.UpdateAPIView):  # faqat PUT/PATCH
    queryset = Ishchi.objects.all()
    serializer_class = WorkersSerializers

class WorkersDeleteApiView(generics.DestroyAPIView):  # faqat DELETE
    queryset = Ishchi.objects.all()
    serializer_class = WorkersSerializers








#Employers Apies
class EmployersListApi(generics.ListAPIView):
    queryset = Ishberuvchi.objects.all()
    serializer_class = EmployersSerializers


class EmployersDetailApiView(generics.RetrieveAPIView):
    queryset = Ishberuvchi.objects.all()
    serializer_class = EmployersSerializers

class EmployersDeleteApiView(generics.DestroyAPIView):
    queryset = Ishberuvchi.objects.all()
    serializer_class = EmployersSerializers

class EmployersUpdateApiView(generics.UpdateAPIView):
    queryset = Ishberuvchi.objects.all()
    serializer_class = EmployersSerializers

class EmployersCreateApiView(generics.CreateAPIView):
    queryset = Ishchi.objects.all()
    serializer_class = EmployersSerializers





class WorkersViewSet(ModelViewSet):
    queryset = Ishchi.objects.all()
    serializer_class = WorkersSerializers
