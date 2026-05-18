from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse  # ADD THIS

def home(request):  # ADD THIS
    return HttpResponse("<h1>🚀 Xeverse API is Running!</h1><p>Go to <a href='/api/tasks/'>/api/tasks/</a> to see your API</p>")

urlpatterns = [
    path('', home),  # ADD THIS LINE (put it FIRST)
    path('admin/', admin.site.urls),
    path('api/', include('items.urls')),
]