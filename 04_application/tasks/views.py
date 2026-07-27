from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def health_check(request):
    return Response({"status": "healthy", "service": "alive"})

@api_view(['GET', 'POST'])
def task_list(request):
    if request.method == 'GET':
        tasks = [
            {"id": 1, "title": "Sample Task", "completed": False}
        ]
        return Response(tasks)
    elif request.method == 'POST':
        return Response(
            {"message": "Task created", "id": 2},
            status=status.HTTP_201_CREATED
        )

@api_view(['GET', 'PUT', 'DELETE'])
def task_detail(request, pk):
    if request.method == 'GET':
        return Response({"id": pk, "title": f"Task {pk}", "completed": False})
    elif request.method == 'PUT':
        return Response({"message": f"Task {pk} updated"})
    elif request.method == 'DELETE':
        return Response({"message": f"Task {pk} deleted"})
