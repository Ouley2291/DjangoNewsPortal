from django import forms
from .models import Article, Comment, Category

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('content',)

        widgets = {
            'content': forms.Textarea(attrs={
                "placeholder": "Comment on this article.....",
                "rows": 3,
                "class": "w-full px-6 py-4 rounded-xl border focus:ring-2 focus:ring-indigo-500"
            })
        }

class NewArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'subtitle', 'category', 'content', 'thumbnail']

    title = forms.CharField(widget=forms.TextInput(attrs={
        "placeholder": 'Title',
        "class": 'w-full rounded-xl px-6 py-4'
    }))

    subtitle = forms.CharField(widget=forms.Textarea(attrs={
        "placeholder": 'Subtitle',
        "class": 'w-full rounded-xl px-6 py-4',
        "rows": 3
    }))

    category = forms.ModelChoiceField(queryset=Category.objects.all(), widget=forms.Select(attrs={
        "placeholder": 'Category',
        "class": 'w-full rounded-xl px-6 py-4'
    }))

    thumbnail = forms.ImageField(widget=forms.ClearableFileInput(attrs={
        "placeholder": 'Thumbnail',
        "class": 'w-full rounded-xl px-4 py-3'
    }))


class SearchForm(forms.Form):
    input = forms.CharField(required=False, max_length=100, widget=forms.TextInput(attrs={
        "placeholder": 'search',
        "class": 'w-full rounded-xl px-6 py-4 border'
    }))
