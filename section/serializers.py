from rest_framework import serializers

from section.models import Module

from unit.models import Lesson
from unit.serializers import LessonSerializer

from task_management.models import Task
from task_management.serializers import TaskSerializer

class ModuleSerializer(serializers.ModelSerializer):

    lessons=serializers.SerializerMethodField(read_only=True)

    tasks=serializers.SerializerMethodField(read_only=True)

    class Meta:

        model=Module

        fields="__all__"

        read_only_fields=["id","trainer","created_at","updated_at","course","module_no"]

    def get_lessons(self,obj):

        lessons=Lesson.objects.filter(module=obj)

        serializer_instance=LessonSerializer(lessons,many=True)

        return serializer_instance.data


    def get_tasks(self,obj):

        tasks=Task.objects.filter(module=obj)

        serializer_instance=TaskSerializer(tasks,many=True)

        return serializer_instance.data
    