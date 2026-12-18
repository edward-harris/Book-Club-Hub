from django.urls import path
from django.contrib import admin
from . import views
from .api_views import (
    BookListAPIView,
    MemberListAPIView,
    ClubListAPIView,
    MeetingListAPIView,
    ReviewListAPIView,
)

urlpatterns = [
    path("", views.home, name="home"),
    path(
    "api/books/",
    BookListAPIView.as_view(),
    name="api_book_list",
    ),
    path(
    "api/members/",
    MemberListAPIView.as_view(),
    name="api_member_list",
    ),
    path("books/", views.book_list, name="book_list"),
    path("members/", views.member_list, name="member_list"),
    path("clubs/", views.club_list, name="club_list"),
    path("meetings/", views.meeting_list, name="meeting_list"),
    path("reviews/", views.review_list, name="review_list"),
    path("books/<int:pk>/", views.book_detail, name="book_detail"),
    path("members/<int:pk>/", views.member_detail, name="member_detail"),
    path("clubs/<int:pk>/", views.club_detail, name="club_detail"),
    path("meetings/<int:pk>/", views.meeting_detail, name="meeting_detail"),
    path("reviews/<int:pk>/", views.review_detail, name="review_detail"),
    path("books/create/", views.book_create, name="book_create"),
    path("books/<int:pk>/update/", views.book_update, name="book_update"),
    path("books/<int:pk>/delete/", views.book_delete, name="book_delete"),
    path("members/create/", views.member_create, name="member_create"),
    path("members/<int:pk>/update/", views.member_update, name="member_update"),
    path("members/<int:pk>/delete/", views.member_delete, name="member_delete"),
    path("clubs/create/", views.club_create, name="club_create"),
    path("clubs/<int:pk>/update/", views.club_update, name="club_update"),
    path("clubs/<int:pk>/delete/", views.club_delete, name="club_delete"),
    path("meetings/create/", views.meeting_create, name="meeting_create"),
    path("meetings/<int:pk>/update/", views.meeting_update, name="meeting_update"),
    path("meetings/<int:pk>/delete/", views.meeting_delete, name="meeting_delete"),
    path(
        "meetings/<int:pk>/update/",
        views.meeting_update,
        name="meeting_update",
    ),
    path(
        "meetings/<int:pk>/delete/",
        views.meeting_delete,
        name="meeting_delete",
    ),
    path("reviews/create/", views.review_create, name="review_create"),

    path(
        "reviews/<int:pk>/update/",
        views.review_update,
        name="review_update"
    ),

    path(
    "reviews/<int:pk>/delete/",
    views.review_delete,
    name="review_delete"
  ),

    path(
    "api/members/",
    MemberListAPIView.as_view(),
    name="api_member_list",
    ),

    path(
    "api/clubs/",
    ClubListAPIView.as_view(),
    name="api_club_list",
    ),

    path(
    "api/meetings/",
    MeetingListAPIView.as_view(),
    name="api_meeting_list",
),

    path(
        "api/reviews/",
        ReviewListAPIView.as_view(),
        name="api_review_list",
    ),
]