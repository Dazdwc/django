from django.urls import path
from tutorial1.views import index

app_name = 'tutorial1'

urlpatterns = [
    path('', index, name='index'),
]