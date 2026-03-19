from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Book, Wishlist, Message
from .forms import BookForm, MessageForm, SearchForm

def home_view(request):
    recent_books = Book.objects.filter(is_sold=False, is_active=True)[:8]
    categories = Book._meta.get_field('category').choices
    return render(request, 'books/home.html', {
        'recent_books': recent_books,
        'categories': categories,
    })

def book_list_view(request):
    form = SearchForm(request.GET)
    books = Book.objects.filter(is_sold=False, is_active=True)

    if form.is_valid():
        q = form.cleaned_data.get('q')
        category = form.cleaned_data.get('category')
        condition = form.cleaned_data.get('condition')
        min_price = form.cleaned_data.get('min_price')
        max_price = form.cleaned_data.get('max_price')

        if q:
            books = books.filter(Q(title__icontains=q) | Q(author__icontains=q) | Q(subject__icontains=q))
        if category:
            books = books.filter(category=category)
        if condition:
            books = books.filter(condition=condition)
        if min_price is not None:
            books = books.filter(price__gte=min_price)
        if max_price is not None:
            books = books.filter(price__lte=max_price)

    return render(request, 'books/book_list.html', {'books': books, 'form': form})

def book_detail_view(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.views_count += 1
    book.save(update_fields=['views_count'])

    message_form = MessageForm()
    book_messages = []
    in_wishlist = False

    if request.user.is_authenticated:
        in_wishlist = Wishlist.objects.filter(user=request.user, book=book).exists()
        if book.seller == request.user or request.user.is_staff:
            book_messages = Message.objects.filter(book=book)

        if request.method == 'POST':
            message_form = MessageForm(request.POST)
            if message_form.is_valid():
                msg = message_form.save(commit=False)
                msg.sender = request.user
                msg.receiver = book.seller
                msg.book = book
                msg.save()
                messages.success(request, 'Message sent to the seller!')
                return redirect('book_detail', pk=pk)

    related_books = Book.objects.filter(
        category=book.category, is_sold=False, is_active=True
    ).exclude(pk=book.pk)[:4]

    return render(request, 'books/book_detail.html', {
        'book': book,
        'message_form': message_form,
        'book_messages': book_messages,
        'in_wishlist': in_wishlist,
        'related_books': related_books,
    })

@login_required
def add_book_view(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.seller = request.user
            book.save()
            messages.success(request, 'Book listed successfully!')
            return redirect('book_detail', pk=book.pk)
    else:
        form = BookForm()
    return render(request, 'books/book_form.html', {'form': form, 'action': 'List'})

@login_required
def edit_book_view(request, pk):
    book = get_object_or_404(Book, pk=pk, seller=request.user)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_detail', pk=book.pk)
    else:
        form = BookForm(instance=book)
    return render(request, 'books/book_form.html', {'form': form, 'action': 'Update', 'book': book})

@login_required
def delete_book_view(request, pk):
    book = get_object_or_404(Book, pk=pk, seller=request.user)
    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book listing deleted.')
        return redirect('profile')
    return render(request, 'books/book_confirm_delete.html', {'book': book})

@login_required
def mark_sold_view(request, pk):
    book = get_object_or_404(Book, pk=pk, seller=request.user)
    book.is_sold = True
    book.save()
    messages.success(request, f'"{book.title}" marked as sold!')
    return redirect('profile')

@login_required
def toggle_wishlist_view(request, pk):
    book = get_object_or_404(Book, pk=pk)
    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, book=book)
    if not created:
        wishlist_item.delete()
        messages.info(request, 'Removed from wishlist.')
    else:
        messages.success(request, 'Added to wishlist!')
    return redirect('book_detail', pk=pk)

@login_required
def wishlist_view(request):
    wishlist = Wishlist.objects.filter(user=request.user).select_related('book')
    return render(request, 'books/wishlist.html', {'wishlist': wishlist})

@login_required
def inbox_view(request):
    received = Message.objects.filter(receiver=request.user).select_related('sender', 'book').order_by('-created_at')
    sent = Message.objects.filter(sender=request.user).select_related('receiver', 'book').order_by('-created_at')
    received.filter(is_read=False).update(is_read=True)
    return render(request, 'books/inbox.html', {'received': received, 'sent': sent})

def category_view(request, category):
    books = Book.objects.filter(category=category, is_sold=False, is_active=True)
    cat_display = dict(Book._meta.get_field('category').choices).get(category, category)
    return render(request, 'books/book_list.html', {
        'books': books,
        'form': SearchForm(),
        'category_title': cat_display
    })
