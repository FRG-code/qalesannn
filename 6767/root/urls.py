from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from app.views import IndexView, ProductDetailView
from root import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='index'),
    path('product-detail/<int:pk>', ProductDetailView.as_view(), name='product-detail'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

