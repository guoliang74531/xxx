from django.contrib import admin
from django.urls import path,include
from cmdb import views
from cmdb import urls as cmdb_urls
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('cmdb.urls')),
]
