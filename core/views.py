from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Book, Member, Club, Meeting, Review
def book_list(request):
    books = Book.objects.all()

    print("BOOKS =", books)
    print("COUNT =", books.count())

    return render(
        request,
        "core/books/book_list.html",
        {"books": books}
    )

def member_list(request):
    members = Member.objects.all()
    return render(
        request,
        "core/members/member_list.html",
        {"members": members}
    )

def club_list(request):
    clubs = Club.objects.all()
    return render(
        request,
        "core/clubs/club_list.html",
        {"clubs": clubs}
    )

 
def meeting_list(request):
    meetings = Meeting.objects.all()
    return render(request, "core/meetings/meeting_list.html", {"meetings": meetings})

def review_list(request):
    reviews = Review.objects.all()
    return render(request, "core/reviews/review_list.html", {"reviews": reviews})

from .models import Book, Member, Club, Meeting, Review

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "core/books/book_detail.html", {"book": book})

def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)
    return render(request, "core/members/member_detail.html", {"member": member})

def club_detail(request, pk):
    club = get_object_or_404(Club, pk=pk)
    return render(request, "core/clubs/club_detail.html", {"club": club})

def meeting_detail(request, pk):
    meeting = get_object_or_404(Meeting, pk=pk)
    return render(request, "core/meetings/meeting_detail.html", {"meeting": meeting})

def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)
    return render(request, "core/reviews/review_detail.html", {"review": review})
