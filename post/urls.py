from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('det/<int:post_id>', views.detail, name='detail'),
]
