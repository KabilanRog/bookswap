from django import forms
from .models import Book, Message

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'isbn', 'category', 'subject', 'edition',
                  'condition', 'price', 'original_price', 'description', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
        self.fields['image'].widget.attrs['class'] = 'form-control'

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Type your message to the seller...', 'class': 'form-control'}),
        }
        labels = {'content': ''}

class SearchForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'placeholder': 'Search books by title, author, subject...',
        'class': 'form-control form-control-lg'
    }))
    category = forms.ChoiceField(required=False, choices=[('', 'All Categories')] + Book._meta.get_field('category').choices,
                                  widget=forms.Select(attrs={'class': 'form-control'}))
    condition = forms.ChoiceField(required=False, choices=[('', 'Any Condition')] + Book._meta.get_field('condition').choices,
                                   widget=forms.Select(attrs={'class': 'form-control'}))
    min_price = forms.DecimalField(required=False, widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Min ₹'}))
    max_price = forms.DecimalField(required=False, widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Max ₹'}))
