from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.FloatField()
    stock = models.IntegerField(default=0)
    categoria = models.CharField(max_length=100, default="General")
    imagen = models.ImageField(upload_to='producto/', blank=True, null=True)

    def __str__(self):
        return self.nombre

class Pedido(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.IntegerField(default=1)
    fecha = models.DateTimeField(auto_now_add=True)
    pagado = models.BooleanField(default=False)

    def total(self):
        return self.cantidad * self.producto.precio

    def __str__(self):
        return f"Pedido {self.id}"
