
from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, ParentProfile, TeacherProfile, TeacherDiploma

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 
                 'role', 'phone_number', 'profile_picture', 'is_verified')

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'first_name', 'last_name', 
                 'role', 'phone_number')

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')
        
        if username and password:
            user = authenticate(username=username, password=password)
            if user:
                if user.is_active:
                    data['user'] = user
                else:
                    raise serializers.ValidationError("Compte désactivé")
            else:
                raise serializers.ValidationError("Identifiants invalides")
        else:
            raise serializers.ValidationError("Username et password requis")
        return data

class ParentProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = ParentProfile
        fields = '__all__'

class ParentProfileCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParentProfile
        fields = ('address', 'city')

class TeacherProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    average_rating = serializers.DecimalField(max_digits=3, decimal_places=2, read_only=True)
    
    class Meta:
        model = TeacherProfile
        fields = '__all__'

class TeacherProfileCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeacherProfile
        fields = ('bio', 'experience_years', 'hourly_rate', 'is_negotiable', 'address', 'city')

class TeacherDiplomaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeacherDiploma
        fields = '__all__'

