from django.urls import path
from . import views

app_name = "children"
urlpatterns = [
    path("", views.IndexView.as_view(), name='index'),
    path("<int:pk>/", views.ChildView.as_view(), name='child'),
    path("/status/", views.StatusView.as_view(), name='status'),
]
