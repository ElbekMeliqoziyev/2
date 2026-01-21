from rest_framework import serializers
from .models import Movie
from datetime import datetime

class MovieSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only = True)
    name = serializers.CharField(max_length=150, required= True)
    rejissor = serializers.CharField(max_length=150)
    year = serializers.IntegerField(min_value = 0,max_value = datetime.now().year)
    duration = serializers.IntegerField(max_value = 600, min_value = 0)
    rating = serializers.DecimalField(max_value=11, min_value=0, max_digits=2, decimal_places=1)
    price = serializers.DecimalField(min_value= 0, max_digits=7, decimal_places=1)

    def create(self, validated_data):
        movie = Movie.objects.create(**validated_data)

        return movie
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get("name", instance.name)
        instance.rejissor = validated_data.get("rejissor", instance.rejissor)
        instance.year = validated_data.get("year", instance.year)
        instance.duration = validated_data.get("duration", instance.duration)
        instance.rating = validated_data.get("rating", instance.rating)
        instance.price = validated_data.get("price", instance.price)
        instance.save()
        return instance
    
    def validate_name(self, name):
        if Movie.objects.filter(name=name).exists():
            raise serializers.ValidationError(detail="Film nomi takrorlanmasligi kerak")
        return name
        
    def validate(self, data):
        rating = data.get('rating')
        price = data.get('price')
        duration = data.get('duration')
        rejissor = data.get('rejissor')

        if rating < 5 and price > 50000:
            raise serializers.ValidationError(detail="price 50 000 dan katta bo‘lmasin")
        
        if duration > 180 and rating < 6:
            raise serializers.ValidationError(detail="rating 6 dan katta bo‘lishi shart")
        

        for i in rejissor:
            if i.isalpha() or i.isspace():
                pass
            else:
                raise serializers.ValidationError(detail="Faqat harflar va bo‘sh joylardan iborat bo‘lsin")
            
        return data
        


