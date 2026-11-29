from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from unit.models import Lesson
from unit.serializers import LessonSerializer

from section.models import Module
from programs.permissions import IsOwner


class LessonCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAdminUser]

    def post(self,request,pk):

        module_obj=get_object_or_404(Module,id=pk)

        form_data=request.data

        serializer_instance=LessonSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(trainer=request.user,module=module_obj)

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class LessonRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    serializer_class=LessonSerializer
    queryset=Lesson.objects.all()