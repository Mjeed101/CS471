from django.shortcuts import render, redirect, get_object_or_404

from django.db.models import Q, Count, Sum, Avg, Max, Min, F

from .models import Book, Address
from .forms import BookForm
from apps.usermodule.models import Publisher
from apps.usermodule.models import Book as Book9


def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")


def links(request):
    return render(request, "bookmodule/links.html")


def formatting(request):
    return render(request, "bookmodule/formatting.html")


def listing(request):
    return render(request, "bookmodule/listing.html")


def tables(request):
    return render(request, "bookmodule/tables.html")


def __getBooksList():
    book1 = {'id': 12344321, 'title': 'Continuous Delivery', 'author': 'J.Humble and D. Farley'}
    book2 = {'id': 56788765, 'title': 'Reversing: Secrets of Reverse Engineering', 'author': 'E. Eilam'}
    book3 = {'id': 43211234, 'title': 'The Hundred-Page Machine Learning Book', 'author': 'Andriy Burkov'}
    return [book1, book2, book3]


def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): contained = True
            if not contained and isAuthor and string in item['author'].lower(): contained = True

            if contained: newBooks.append(item)
        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, "bookmodule/search.html")



def simple_query(request):
    mybooks=Book.objects.filter(title__icontains='and') # <- multiple objects
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})


def complex_query(request):
    mybooks=books=Book.objects.filter(author__isnull = False).filter(title__icontains='and').filter(edition__gte = 2).exclude(price__lte = 100)[:10]
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')


def lab8_task1(request):
    mybooks = Book.objects.filter(Q(price__lte = 80))
    return render(request, 'bookmodule/lab8_task1.html', {'books':mybooks})


def lab8_task2(request):
    mybooks = Book.objects.filter(Q(edition__gt = 3) & (Q(title__icontains = 'qu') | Q(author__icontains = 'qu')))
    return render(request, 'bookmodule/lab8_task2.html', {'books':mybooks})


def lab8_task3(request):
    mybooks = Book.objects.filter(~Q(edition__gt = 3) & (~Q(title__icontains = 'qu') | ~Q(author__icontains = 'qu')))
    return render(request, 'bookmodule/lab8_task3.html', {'books':mybooks})


def lab8_task4(request):
    mybooks = Book.objects.order_by('title')
    return render(request, 'bookmodule/lab8_task4.html', {'books':mybooks})


def lab8_task5(request):
    result = Book.objects.aggregate(count = Count('id'), total = Sum('price'), average = Avg('price'), maximum = Max('price'), minimum = Min('price'))
    return render(request, 'bookmodule/lab8_task5.html', {'result':result})


def lab8_task7(request):
    cities = Address.objects.annotate(num_students = Count('student'))
    return render(request, 'bookmodule/lab8_task7.html', {'cities':cities})


def lab9_task1(request):
    total = Book9.objects.aggregate(total = Sum('quantity'))['total']
    mybooks = Book9.objects.annotate(percentage = F('quantity') * 100.0 / total)
    return render(request, 'bookmodule/lab9_task1.html', {'books':mybooks, 'total':total})


def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock = Sum('book__quantity'))
    return render(request, 'bookmodule/lab9_task2.html', {'publishers':publishers})


def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_book = Min('book__pubdate'))
    for p in publishers:
        p.oldest = p.book_set.order_by('pubdate').first()
    return render(request, 'bookmodule/lab9_task3.html', {'publishers':publishers})


def lab9_task4(request):
    publishers = Publisher.objects.annotate(avg_price = Avg('book__price'), min_price = Min('book__price'), max_price = Max('book__price'))
    return render(request, 'bookmodule/lab9_task4.html', {'publishers':publishers})


def lab9_task5(request):
    publishers = Publisher.objects.annotate(high_rated = Count('book', filter = Q(book__rating__gte = 4)))
    return render(request, 'bookmodule/lab9_task5.html', {'publishers':publishers})


def lab9_task6(request):
    publishers = Publisher.objects.annotate(num_books = Count('book', filter = Q(book__price__gt = 50) & Q(book__quantity__lt = 5) & Q(book__quantity__gte = 1)))
    return render(request, 'bookmodule/lab9_task6.html', {'publishers':publishers})


def lab9_part1_listbooks(request):
    mybooks = Book.objects.all().order_by('id')
    return render(request, 'bookmodule/lab9_part1/listbooks.html', {'books':mybooks})


def lab9_part1_addbook(request):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        edition = request.POST.get('edition')
        Book.objects.create(title = title, author = author, price = float(price), edition = int(edition))
        return redirect('books.lab9_part1_listbooks')
    return render(request, 'bookmodule/lab9_part1/addbook.html')


def lab9_part1_editbook(request, id):
    book = get_object_or_404(Book, id = id)
    if request.method == "POST":
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.price = float(request.POST.get('price'))
        book.edition = int(request.POST.get('edition'))
        book.save()
        return redirect('books.lab9_part1_listbooks')
    return render(request, 'bookmodule/lab9_part1/editbook.html', {'book':book})


def lab9_part1_deletebook(request, id):
    book = get_object_or_404(Book, id = id)
    book.delete()
    return redirect('books.lab9_part1_listbooks')


def lab9_part2_listbooks(request):
    mybooks = Book.objects.all().order_by('id')
    return render(request, 'bookmodule/lab9_part2/listbooks.html', {'books':mybooks})


def lab9_part2_addbook(request):
    form = BookForm()
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books.lab9_part2_listbooks')
    return render(request, 'bookmodule/lab9_part2/addbook.html', {'form':form})


def lab9_part2_editbook(request, id):
    book = get_object_or_404(Book, id = id)
    form = BookForm(instance = book)
    if request.method == "POST":
        form = BookForm(request.POST, instance = book)
        if form.is_valid():
            form.save()
            return redirect('books.lab9_part2_listbooks')
    return render(request, 'bookmodule/lab9_part2/editbook.html', {'form':form, 'book':book})


def lab9_part2_deletebook(request, id):
    book = get_object_or_404(Book, id = id)
    book.delete()
    return redirect('books.lab9_part2_listbooks')
