from django import forms
from .models import Book, Member, Club, Meeting, Review

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = "__all__"


class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = "__all__"


class ClubForm(forms.ModelForm):
    class Meta:
        model = Club
        fields = "__all__"
            
            
class MeetingForm(forms.ModelForm):
    class Meta:
        model = Meeting
        fields = "__all__"

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        print("BOOKS:", list(Book.objects.all()))
        print("MEMBERS:", list(Member.objects.all()))