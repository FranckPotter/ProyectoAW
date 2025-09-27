# usuarios/serializers.py
from rest_framework import serializers
from .models import Rol, Usuario

class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = "__all__"

class UsuarioListSerializer(serializers.ModelSerializer):
    rol = RolSerializer(read_only=True)
    class Meta:
        model = Usuario
        exclude = ["password"]

class UsuarioWriteSerializer(serializers.ModelSerializer):
    from .models import Rol
    import typing as _t
    password = serializers.CharField(write_only=True, required=True)
    rol = serializers.PrimaryKeyRelatedField(queryset=Rol.objects.all(), required=False, allow_null=True)

    class Meta:
        model = Usuario
        fields = ["id","username","email","first_name","last_name","password","is_active","is_staff","rol"]

    def create(self, vd):
        pwd = vd.pop("password")
        rol = vd.pop("rol", None)
        u = Usuario(**vd); u.set_password(pwd); u.save()
        if rol: u.rol = rol; u.save(update_fields=["rol"])
        return u

    def update(self, inst, vd):
        pwd = vd.pop("password", None)
        rol = vd.pop("rol", None)
        for k,v in vd.items(): setattr(inst, k, v)
        if pwd: inst.set_password(pwd)
        if rol is not None: inst.rol = rol
        inst.save(); return inst
