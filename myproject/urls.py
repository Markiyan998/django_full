
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')),
    path('blog/', include('blog.urls')),
    path('shop/', include('shop.urls')),
    path('', RedirectView.as_view(url='/blog/', permanent=True)),
]
