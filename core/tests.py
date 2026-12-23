from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase
from django.utils import timezone
from .models import Book, Member, Club, Meeting, Review

# Books API Tests
class BookAPITests(APITestCase):

    def setUp(self):
        self.book = Book.objects.create(
            title="Test Book",
            author="Test Author",
            published_year=2020
        )

    def test_book_list_returns_books(self):
        url = reverse("api_book_list")
        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

        self.assertEqual(
            response.data[0]["title"],
            "Test Book"
        )

    def test_book_api_rejects_post(self):
        url = reverse("api_book_list")

        data = {
            "title": "Unauthorized Book",
            "author": "Test Author",
            "published_year": 2026
        }

        response = self.client.post(url, data)

    def test_authenticated_user_cannot_post(self):
        User = get_user_model()

        user = User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )

        self.client.force_authenticate(user=user)

        url = reverse("api_book_list")

        response = self.client.post(
            url,
            {
                "title": "Another Test Book",
                "author": "Test Author",
                "published_year": 2026
            }
        )
        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED
        )


        self.assertEqual(
            Book.objects.count(),
            1
        )
 
# Members API Tests
class MemberAPITests(APITestCase):

    def setUp(self):
        self.member = Member.objects.create(
            name="Test Member",
            email="test@example.com"
        )

    def test_member_list_returns_members(self):
        url = reverse("api_member_list")
        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

        self.assertEqual(
            response.data[0]["name"],
            "Test Member"
        )

        self.assertNotIn(
            "email",
            response.data[0]
        )

    def test_member_api_rejects_post(self):
        url = reverse("api_member_list")

        data = {
            "name": "Unauthorized Member",
            "email": "unauthorized@example.com"
        }

        response = self.client.post(url, data)

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

        self.assertEqual(
            Member.objects.count(),
            1
        )


# Clubs API Tests
class ClubAPITests(APITestCase):

    def setUp(self):
        self.member = Member.objects.create(
            name="Club Test Member",
            email="clubtest@example.com"
        )

        self.club = Club.objects.create(
            name="Test Club",
            description="A club created for testing"
        )

        self.club.members.add(self.member)

    def test_club_list_returns_members(self):
        url = reverse("api_club_list")
        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_club_api_rejects_post(self):
        url = reverse("api_club_list")

        data = {
            "name": "Unauthorized Club",
            "description": "This club should not be created"
        }

        response = self.client.post(url, data)

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

        self.assertEqual(
            Club.objects.count(),
            1
        )
    
class MeetingAPITests(APITestCase):

    def setUp(self):
        self.club = Club.objects.create(
            name="Meeting Test Club",
            description="Club for testing meetings"
        )

        self.book = Book.objects.create(
            title="Meeting Test Book",
            author="Test Author",
            published_year=2020
        )

        self.meeting = Meeting.objects.create(
            club=self.club,
            book=self.book,
            meeting_date=timezone.now(),
            location="Test Library",
            notes="Test meeting notes"
        )

    def test_meeting_list_returns_meetings(self):
        url = reverse("api_meeting_list")
        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

        self.assertEqual(
            response.data[0]["club"],
            self.club.id
        )

        self.assertEqual(
            response.data[0]["book"],
            self.book.id
        )

        self.assertEqual(
            response.data[0]["location"],
            "Test Library"
        )      

    def test_meeting_api_rejects_post(self):
        url = reverse("api_meeting_list")

        data = {
            "club": self.club.id,
            "book": self.book.id,
            "meeting_date": timezone.now().isoformat(),
            "location": "Unauthorized Meeting",
            "notes": "This meeting should not be created"
        }

        response = self.client.post(url, data)

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

        self.assertEqual(
            Meeting.objects.count(),
            1
        )


# Reviews API Tests
class ReviewAPITests(APITestCase):

    def setUp(self):
        self.member = Member.objects.create(
            name="Review Test Member",
            email="reviewtest@example.com"
        )

        self.book = Book.objects.create(
            title="Review Test Book",
            author="Test Author",
            published_year=2020
        )

        self.review = Review.objects.create(
            member=self.member,
            book=self.book,
            rating=5,
            comment="Excellent book!"
        )

    def test_review_list_returns_reviews(self):
        url = reverse("api_review_list")
        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

        self.assertEqual(
            response.data[0]["member"],
            self.member.id
        )

        self.assertEqual(
            response.data[0]["book"],
            self.book.id
        )

        self.assertEqual(
            response.data[0]["rating"],
            5
        )

        self.assertEqual(
            response.data[0]["comment"],
            "Excellent book!"
        )

        self.assertIn(
            "created_at",
            response.data[0]
        )

    def test_review_api_rejects_post(self):
        url = reverse("api_review_list")

        data = {
            "member": self.member.id,
            "book": self.book.id,
            "rating": 5,
            "comment": "Unauthorized review"
        }

        response = self.client.post(url, data)

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

        self.assertEqual(
            Review.objects.count(),
            1
        ) 