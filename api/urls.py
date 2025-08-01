from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from .views import CategoryDetailView, CategoryListView
from .views import TaskDetailView, TaskListView
from .views import UserListView, UserDetailView
import uuid


urlpatterns = [
    path("category/", CategoryListView.as_view(), name = "category_list_view"),
    path("category/<uuid:id>/", CategoryDetailView.as_view(), name="category_detail_view"),
    path("task/", TaskListView.as_view(), name ="task_list_view"),
    path("task/<uuid:id>/", TaskDetailView.as_view(), name ="task_detail_view"),
    path("userprofile/", UserListView.as_view(), name="userprofile_list_view"),
    path("userprofile/<uuid:id>/", UserDetailView.as_view(), name="userprofile_detail_view"),
]

