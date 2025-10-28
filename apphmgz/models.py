from django.db import models


class Usuarios(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    correo = models.CharField(max_length=128)
    clave = models.CharField(max_length=128)
    foto_perfil = models.CharField(max_length=128, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'usuarios'

