from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from enrollment.models import Enrollment
from enrollment.serializers import EnrollmentSerializer
from enrollment.permissions import IsOwner,IsStudent
from programs.models import Course

class EnrollmentCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsStudent]

    def post(self,request,pk):

        course=get_object_or_404(Course,id=pk)

        serializer_instance=EnrollmentSerializer(data={})

        if serializer_instance.is_valid():

            serializer_instance.save(student=request.user,course=course)

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class EnrollmentRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    serializer_class=EnrollmentSerializer
    queryset=Enrollment.objects.all()