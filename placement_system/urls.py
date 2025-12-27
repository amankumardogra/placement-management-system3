
from django.contrib import admin
from django.urls import path
from students.views import dashboard
from companies.views import company_list

urlpatterns = [
 path('admin/', admin.site.urls),
 path('student/', dashboard),
 path('companies/', company_list),
]
