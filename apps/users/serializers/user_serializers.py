from rest_framework import serializers
from apps.users.models import User, UserProfile


class ProfileSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), required=False)
    class Meta:
        model = UserProfile
        fields = ["user", "profile_photo", "bio", "tagline"]


class UserListSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = ["id", "first_name", "username","last_name", "middle_name", "phone_code", "phone"]
    
class UserCreateUpdateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    token = serializers.CharField(read_only=True)
    refresh = serializers.CharField(read_only=True)
    profile = ProfileSerializer()
    profile_id = serializers.PrimaryKeyRelatedField(queryset=UserProfile.objects.all() , required=False)
    
    
    class Meta:
        model = User
        fields = ["id", "first_name","password", "token","refresh","username","last_name", "middle_name", "phone_code", "phone", "profile","profile_id"]
        write_only_fields =["password"]

    def create(self, validated_data):
        password = validated_data.pop('password')
        profile_obj = validated_data.pop('profile')
        user=User.objects.create(**validated_data)
        user_profile = UserProfile.objects.create(**profile_obj)
        user_profile.user = user
        user_profile.save()
        user.set_password(password)
        user.save()
        return user
    
    def update(self,instance, validated_data):
        password = validated_data.pop('password', None)
        profile_obj = validated_data.pop('profile')
        user=instance
        user_profile, created = UserProfile.objects.get_or_create(user=user, 
                                                                  defaults=profile_obj)
        user.first_name = validated_data.get('first_name', user.first_name)
        user.last_name = validated_data.get('first_name', user.first_name)
        user.middle_name = validated_data.get('first_name', user.first_name)
        user.phone_code = validated_data.get('first_name', user.first_name)
        user.phone = validated_data.get('first_name', user.first_name)
        user.save()
        return user