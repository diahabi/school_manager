from django.contrib import admin
from django.urls import path
from students.views import home, student_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('students/', student_list, name='student_list'),
]