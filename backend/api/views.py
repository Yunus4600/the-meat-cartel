from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
@api_view(['GET'])
def get_routes(request):
    """A simple view to list the available API routes."""
    return Response({"message": "API is running..."})
