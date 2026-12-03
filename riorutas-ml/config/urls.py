from django.urls import path, include
from rest_framework.routers import DefaultRouter
from prediccion import views as prediccion_views
from vision.views import ClasificacionViewSet

router = DefaultRouter()
router.register("api/clasificaciones", ClasificacionViewSet, basename="clasificacion")

urlpatterns = [
    path("api/predecir/", prediccion_views.predecir),
    path("api/modelo/", prediccion_views.info_modelo),
    path("", include(router.urls)),
]
