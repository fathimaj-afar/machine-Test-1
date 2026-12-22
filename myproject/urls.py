"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from myapp import views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("all_food/",views.all_food),
    path("all_category",views.all_category),
    path("single_food/<int:id>/",views.single_food),
    path("single_category/<int:id>/",views.single_category),
    path("add_food",views.add_food),
    path("add_category",views.add_category),
    path("update_food/<int:id>/",views.update_food),
    path("update_category<int:id>/",views.update_category),
    path("delete_food/<int:id>/",views.delete_food),
    path("delete_category<int:id>/",views.delete_category),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL, 
        document_root=settings.MEDIA_ROOT
        )