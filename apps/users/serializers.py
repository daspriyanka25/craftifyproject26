from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import CustomUser, UserProfile

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields =['bio','avatar','phone','address']
        
class UserProfileSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = CustomUser
        fields = ['id','username','email','role','first_name','last_name','profile']
        read_only_fields = ['id']
        
        class RegisterSerializer(serializers.ModelSerializer):
            password =serializers.CharField(write_only=True, min_length=8)
            password2 =serializers.CharField(write_only=True)
            
            class Meta:
                model =CustomUser
                fields =['username','email','password','password2','role','first_name','lastname']
                
                def validate(self,data):
                    if data['password'] != data['password2']:
                        raise serializers.ValidationError("passwords do not match.")
                    return data
                
                def create(self,validated_data):
                    validated_data.pop('password2')
                    user = CustomUser.objects.create_user(
                        username=validated_data['username'],
                        email=validated_data['email'],
                        password=validated_data['password'],
                        role=validated_data.get('first_name', ''),
                        last_name=validated_data.get('last_name', ''),
                    )
                    UserProfile.objects.create(user=user)
                    return user
                
        class LoginSerializer(serializers.Serializer):
            email =serializers.EmailField()
            password = serializers.CharField(write_only=True)
            def validate(self,data):
                user = authenticate(username=data['email'], password=data['password'])
                if not user:
                    raise serializers.ValidationError("Invalid credentials.")
                if not user.is_active:
                    raise serializers.ValidationError("Account is disabled.")
                data['user'] = user
                return data            