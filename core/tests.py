from django.urls import reverse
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

        self.assertEqual(len(response.data), 1)

        self.assertEqual(
            response.data[0]["name"],
            "Test Club"
        )

        self.assertEqual(
            response.data[0]["members"],
            [self.member.id]
        )
 
 # Meetings API Tests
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