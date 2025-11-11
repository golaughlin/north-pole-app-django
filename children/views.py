from django.views import generic
from .models import Child, Status

class IndexView(generic.ListView):
    template_name = "children/index.html"
    context_object_name = "children_list"

    def get_queryset(self):
        """Return the list of children"""
        return Child.objects.all().order_by('last_name')


class ChildView(generic.DetailView):
    model = Child
    template_name = "children/child.html"


class StatusView(generic.ListView):
    template_name = "children/status.html"
    context_object_name = "status_log"
    
    def get_queryset(self):
        "Return a list of the status if a child becomes naughty or nice."
        return Status.objects.all().order_by('-changed_at')
