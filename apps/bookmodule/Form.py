from django import forms
from .models import Book, Student, Student2, BookCover

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'authors', 'price', 'quantity', 'pubdate', 'rating', 'publisher']

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'address']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'address': forms.Select(attrs={'class': 'form-control'}),
        }


class Student2Form(forms.ModelForm):
    class Meta:
        model = Student2
        fields = ['name', 'age', 'addresses']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'addresses': forms.CheckboxSelectMultiple(),
        }


class BookCoverForm(forms.ModelForm):
    class Meta:
        model = BookCover
        fields = ['title', 'image']