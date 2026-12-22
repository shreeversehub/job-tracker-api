from rest_framework import filters, viewsets

from .models import Application
from .serializers import ApplicationSerializer


class ApplicationViewSet(viewsets.ModelViewSet):
    """Create, read, update and delete job applications."""

    serializer_class = ApplicationSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["company", "role"]

    def get_queryset(self):
        queryset = Application.objects.all()
        status = self.request.query_params.get("status")
        if status:
            queryset = queryset.filter(status=status)
        return queryset
