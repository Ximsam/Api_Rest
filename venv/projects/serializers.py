from rest_framework import serializers
from .models import Project

class ProjectSerializers(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields =('titulo', 'contenido', 'autor', 'f_publicacion')
        read_only_fields = ('f_publicacion', )