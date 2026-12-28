from rest_framework import serializers
from .models import Listing

class ListingSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Listing
        
        fields = ["id", "owner", "title", "description", "price", "category", "condition", "created_at", "updated_at"]
        read_only_fields = ["id", "owner", "created_at", "updated_at"]
        
        