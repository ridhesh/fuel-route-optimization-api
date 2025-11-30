from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home_view(request):
    return HttpResponse("""
    <h1>Fuel Route API</h1>
    <p>Use POST /api/route/ with JSON data:</p>
    <pre>
    {
        "start_location": "Los Angeles, CA",
        "finish_location": "San Francisco, CA"
    }
    </pre>
    """)

urlpatterns = [
    path('', home_view, name='home'),
    path('admin/', admin.site.urls),
    path('api/', include('route_api.urls')),
]