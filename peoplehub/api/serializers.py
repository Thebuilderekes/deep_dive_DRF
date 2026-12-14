from rest_framework import serializers
from .models import Person


class PersonSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    age = serializers.IntegerField()  # IntegerField is what is used in rest_framework
    city = serializers.CharField(max_length=150)


class PersonModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = "__all__"

