from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Task
from .serializers import TaskSerializer
from .permissions import IsOwnerOrAdmin, IsAdminRole


class TaskListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get_tasks(self, user):
        if user.is_admin():
            return Task.objects.select_related('owner').all()
        return Task.objects.filter(owner=user)

    @swagger_auto_schema(
        operation_summary="List tasks",
        operation_description=(
            "Admins receive all tasks. Regular users receive only their own."
        ),
        manual_parameters=[
            openapi.Parameter('status',   openapi.IN_QUERY, type=openapi.TYPE_STRING),
            openapi.Parameter('priority', openapi.IN_QUERY, type=openapi.TYPE_STRING),
        ],
        responses={200: TaskSerializer(many=True)},
    )
    def get(self, request):
        qs = self.get_tasks(request.user)

        status_filter   = request.query_params.get('status')
        priority_filter = request.query_params.get('priority')

        if status_filter:
            qs = qs.filter(status=status_filter)
        if priority_filter:
            qs = qs.filter(priority=priority_filter)

        serializer = TaskSerializer(qs, many=True)
        return Response({'count': qs.count(), 'results': serializer.data})

    @swagger_auto_schema(
        operation_summary="Create a new task",
        request_body=TaskSerializer,
        responses={201: TaskSerializer},
    )
    def post(self, request):
        serializer = TaskSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                {'error': True, 'detail': serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer.save(owner=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class TaskDetailView(APIView):
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def find_task(self, pk, user):
        task = get_object_or_404(Task, pk=pk)
        self.check_object_permissions(self.request, task)
        return task

    @swagger_auto_schema(
        operation_summary="Retrieve a single task",
        responses={200: TaskSerializer, 404: "Not found"},
    )
    def get(self, request, pk):
        task = self.find_task(pk, request.user)
        return Response(TaskSerializer(task).data)

    @swagger_auto_schema(
        operation_summary="Update a task (full)",
        request_body=TaskSerializer,
        responses={200: TaskSerializer},
    )
    def put(self, request, pk):
        task = self.find_task(pk, request.user)
        serializer = TaskSerializer(task, data=request.data)

        if not serializer.is_valid():
            return Response(
                {'error': True, 'detail': serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Partially update a task",
        request_body=TaskSerializer,
        responses={200: TaskSerializer},
    )
    def patch(self, request, pk):
        task = self.find_task(pk, request.user)
        serializer = TaskSerializer(task, data=request.data, partial=True)

        if not serializer.is_valid():
            return Response(
                {'error': True, 'detail': serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer.save()
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_summary="Delete a task",
        responses={204: "Deleted", 404: "Not found"},
    )
    def delete(self, request, pk):
        task = self.find_task(pk, request.user)
        task.delete()
        return Response(
            {'message': 'Task deleted.'},
            status=status.HTTP_204_NO_CONTENT,
        )


# admin can see all tasks
class AdminAllTasksView(APIView):
    permission_classes = [IsAuthenticated, IsAdminRole]

    @swagger_auto_schema(
        operation_summary="[Admin] List all tasks from every user",
        responses={200: TaskSerializer(many=True)},
    )
    def get(self, request):
        tasks = Task.objects.select_related('owner').all()
        serializer = TaskSerializer(tasks, many=True)
        return Response({'count': tasks.count(), 'results': serializer.data})
