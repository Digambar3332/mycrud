from django.contrib import admin
from django.urls import path , include
from myapp.views import ListTodo
from rest_framework.routers import DefaultRouter


router=DefaultRouter()
router.register(r'listtado',ListTodo,basename='crud-api')
urlpatterns = [
    
    path('', include(router.urls)),
]
