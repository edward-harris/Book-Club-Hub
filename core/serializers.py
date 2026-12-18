from rest_framework import serializers
from .models import Book, Member, Club, Meeting, Review
class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book

        fields = [
            'id',
            'title',
            'author',
            'description',
            'published_year',
            'isbn',
            'cover_image',
        ]

class MemberSerializer(serializers.ModelSerializer):

    class Meta:
        model = Member

        fields = [
            'id',
            'name',
            'joined_date',
        ]

class ClubSerializer(serializers.ModelSerializer):
    members = serializers.PrimaryKeyRelatedField(
        many=True,
        read_only=True
    )

    class Meta:
        model = Club

        fields = [
            'id',
            'name',
            'description',
            'members',
        ]

class MeetingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Meeting
        fields = [
            'id',
            'club',
            'book',
            'meeting_date',
            'location',
            'notes',
        ]

# Reviews API Serializer
class ReviewSerializer(serializers.ModelSerializer):

    class Meta:
        model = Review

        fields = [
            'id',
            'member',
            'book',
            'rating',
            'comment',
            'created_at',
        ]