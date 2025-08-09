from rest_framework.viewsets import ModelViewSet
from .models import Producto
from .serializers import ProductoSerializer

class ProductoViewSet(ModelViewSet):
    """CRUD para Producto.
    Rutas (Router):
      - GET/POST    /api/productos/
      - GET/PUT/PATCH/DELETE  /api/productos/{id}/
    """
    queryset = Producto.objects.all().order_by('-creado')
    serializer_class = ProductoSerializer

    # Filtro simple por nombre: ?q=
    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.query_params.get('q')
        if q:
            qs = qs.filter(nombre__icontains=q)
        return qs