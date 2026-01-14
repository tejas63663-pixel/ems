from django.contrib import admin
from django.urls import path
from employees import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard),
    path('employees/', views.employee_list),
    path('add/', views.add_employee),
    path('profile/', views.profile),
    path('about/', views.about),
]
