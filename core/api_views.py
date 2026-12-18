from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Book, Member, Club, Meeting, Review

from .serializers import (
    BookSerializer,
    MemberSerializer,
    ClubSerializer,
    MeetingSerializer,
    ReviewSerializer,
)

# Books API
class BookListAPIView(generics.ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Members API
class MemberListAPIView(generics.ListAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Clubs API
class ClubListAPIView(generics.ListAPIView):
    queryset = Club.objects.prefetch_related("members").all()
    serializer_class = ClubSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


# Meetings API
class MeetingListAPIView(generics.ListAPIView):
    queryset = Meeting.objects.all()
    serializer_class = MeetingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

# Reviews API
class ReviewListAPIView(generics.ListAPIView):
    queryset = Review.objects.select_related("member", "book").all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]