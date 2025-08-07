
from django.contrib import admin
from django.urls import path,include
from tasks.views import home,contact
from core.views import home
from debug_toolbar.toolbar import debug_toolbar_urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home'),
    path('home/',home),
    path("contact/",contact),
    path('users/',include('users.urls')),
    # path('show_task/',show_task)
    path("tasks/",include("tasks.urls")),
]+ debug_toolbar_urls()
