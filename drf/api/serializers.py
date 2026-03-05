from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['name','city','phno']
    
    
    #Field Level Validation
    def validate_phno(self,value):
        if len(str(value))!=10:
            raise serializers.ValidationError('Phone Number must be 10 Digits')
        return value

    #Object level Validation
    def validate(self, attrs):
        nm = attrs.get('name')
        c = attrs.get('city')
        if nm.lower() == 'akhand' and c.lower() != 'jld':
            raise serializers.ValidationError('City must be JLD')
        return attrs