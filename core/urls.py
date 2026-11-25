from django.urls import path
from django.contrib import admin

from . import views

urlpatterns = [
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
]
