
# Create your views here.
from .models import (
    Book,
    Member,
    Club,
    Meeting,
    Review,
)
from django.shortcuts import render, get_object_or_404, redirect
from .forms import BookForm, MemberForm, ClubForm
from .forms import (
    BookForm,
    MemberForm,
    ClubForm,
    MeetingForm,
)
from .forms import BookForm, MemberForm, ClubForm, MeetingForm, ReviewForm

def book_list(request):
    books = Book.objects.all()

    print("BOOKS =", books)
    print("COUNT =", books.count())

    return render(
        request,
        "core/books/book_list.html",
        {"books": books}
    )
def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("book_list")

    else:
        form = BookForm()

    return render(
        request,
        "core/books/book_form.html",
        {"form": form},
    )

def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm(instance=book)
    return render(
        request,
        "core/books/book_form.html",
        {"form": form},
    )

def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        book.delete()
        return redirect("book_list")

    return render(
        request,
        "core/books/book_confirm_delete.html",
        {"book": book},
    )

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "core/books/book_detail.html", {"book": book})


def club_list(request):
    clubs = Club.objects.all()
    return render(
        request,
        "core/clubs/club_list.html",
        {"clubs": clubs}
    )

def club_detail(request, pk):
    club = get_object_or_404(Club, pk=pk)
    return render(request, "core/clubs/club_detail.html", {"club": club})

def club_delete(request, pk):
    club = get_object_or_404(Club, pk=pk)

    if request.method == "POST":
        club.delete()
        return redirect("club_list")

    return render(
        request,
        "core/clubs/club_confirm_delete.html",
        {"club": club},
    )
def club_create(request):
    if request.method == "POST":
        form = ClubForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("club_list")

    else:
        form = ClubForm()

    return render(
        request,
        "core/clubs/club_form.html",
        {"form": form},
    )




def meeting_list(request):
    meetings = Meeting.objects.all()
    return render(request, "core/meetings/meeting_list.html", {"meetings": meetings})

def review_list(request):
    reviews = Review.objects.all()
    return render(request, "core/reviews/review_list.html", {"reviews": reviews})

def member_list(request):
    members = Member.objects.all()

    return render(
        request,
        "core/members/member_list.html",
        {"members": members},
    )


def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)
    return render(request, "core/members/member_detail.html", {"member": member})

def meeting_detail(request, pk):
    meeting = get_object_or_404(Meeting, pk=pk)
    return render(request, "core/meetings/meeting_detail.html", {"meeting": meeting})

def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)
    return render(request, "core/reviews/review_detail.html", {"review": review})

def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)

    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)

        if form.is_valid():
            form.save()
            return redirect("member_detail", pk=member.pk)

    else:
        form = MemberForm(instance=member)

    return render(
        request,
        "core/members/member_form.html",
        {"form": form},
    )

def member_create(request):
    if request.method == "POST":
        form = MemberForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("member_list")

    else:
        form = MemberForm()

    return render(
        request,
        "core/members/member_form.html",
        {"form": form},
    )

def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)

    if request.method == "POST":
        member.delete()
        return redirect("member_list")

    return render(
        request,
        "core/members/member_confirm_delete.html",
        {"member": member},
    )


def club_update(request, pk):
    club = get_object_or_404(Club, pk=pk)

    if request.method == "POST":
        form = ClubForm(request.POST, instance=club)

        if form.is_valid():
            form.save()
            return redirect("club_detail", pk=club.pk)

    else:
        form = ClubForm(instance=club)

    return render(
        request,
        "core/clubs/club_form.html",
        {"form": form},
    )

def meeting_update(request, pk):
    meeting = get_object_or_404(Meeting, pk=pk)

    if request.method == "POST":
        form = MeetingForm(
            request.POST,
            instance=meeting
        )

        if form.is_valid():
            form.save()
            return redirect(
                "meeting_detail",
                pk=meeting.pk
            )

    else:
        form = MeetingForm(instance=meeting)

    return render(
        request,
        "core/meetings/meeting_form.html",
        {"form": form},
    )

def meeting_delete(request, pk):
    meeting = get_object_or_404(Meeting, pk=pk)

    if request.method == "POST":
        meeting.delete()
        return redirect("meeting_list")

    return render(
        request,
        "core/meetings/meeting_confirm_delete.html",
        {"meeting": meeting},
    )

def meeting_create(request):
    if request.method == "POST":
        form = MeetingForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("meeting_list")

    else:
        form = MeetingForm()

    return render(
        request,
        "core/meetings/meeting_form.html",
        {"form": form},
    )

def review_create(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("review_list")

    else:
        form = ReviewForm()

    return render(
        request,
        "core/reviews/review_form.html",
        {"form": form},
    )

def review_update(request, pk):
    review = get_object_or_404(Review, pk=pk)

    if request.method == "POST":
        form = ReviewForm(
            request.POST,
            instance=review
        )

        if form.is_valid():
            form.save()
            return redirect(
                "review_detail",
                pk=review.pk
            )

    else:
        form = ReviewForm(instance=review)

    return render(
        request,
        "core/reviews/review_form.html",
        {"form": form},
    )

def review_delete(request, pk):
    review = get_object_or_404(Review, pk=pk)

    if request.method == "POST":
        review.delete()
        return redirect("review_list")

    return render(
        request,
        "core/reviews/review_confirm_delete.html",
        {"review": review},
    )

def home(request):
    context = {
        "book_count": Book.objects.count(),
        "member_count": Member.objects.count(),
        "club_count": Club.objects.count(),
        "meeting_count": Meeting.objects.count(),
        "review_count": Review.objects.count(),
    }

    return render(
        request,
        "core/home.html",
        context,
    )
