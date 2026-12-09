from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework.response import Response
from rest_framework import authentication

from programs.models import Course

from feedback.models import Review
from feedback.serializers import ReviewSerializer

from enrollment.permissions import IsOwner,IsStudent

class ReviewCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsStudent]

    def post(self,request,pk):

        course=get_object_or_404(Course,id=pk)

        form_data=request.data

        serializer_instance=ReviewSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(student=request.user,course=course)

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)


class ReviewRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsOwner]

    serializer_class=ReviewSerializer
    queryset=Review.objects.all()
