from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Address, Student, Publisher, Author, Book, Student2, Address2, BookCover
from django.db.models import Q, Sum, Avg, Max, Min, Count
import datetime
import os, csv, random
from django.conf import settings
from dateutil import parser
from .Form import BookForm, StudentForm, Student2Form, BookCoverForm

@login_required(login_url='books.lab12.login')
def index(request):
    return render(request, "bookmodule/index.html")
 
@login_required(login_url='books.lab12.login')
def list_books(request):
    return render(request, 'bookmodule/list_books.html')
 
@login_required(login_url='books.lab12.login')
def viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')
 
@login_required(login_url='books.lab12.login')
def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')


@login_required(login_url='books.lab12.login')
def viewbook(request, bookId):
    book1 = {'id':123, 'title':'Continuous Delivery', 'author':'J.Humble and D.Farley'}
    book2 = {'id':456, 'title':'Secrets of Reverse Engineering', 'author':'E. Eilam'}
    targetBook = None
    if book1['id'] == bookId: targetBook = book1
    if book2['id'] == bookId: targetBook = book2
    context = {'book':targetBook} 
    return render(request, 'bookmodule/show.html', context)

@login_required(login_url='books.lab12.login')
def links_view(request):
    return render(request, 'bookmodule/links.html')

@login_required(login_url='books.lab12.login')
def formatting_view(request):
    return render(request, 'bookmodule/formatting.html')

@login_required(login_url='books.lab12.login')
def listing_view(request):
    return render(request, 'bookmodule/listing.html')

@login_required(login_url='books.lab12.login')
def tables_view(request):
    Book.objects.all().delete()
    Author.objects.all().delete()
    Publisher.objects.all().delete()

    p1 = Publisher.objects.create(name='Jarir Bookstore', location='Riyadh')
    p2 = Publisher.objects.create(name='Obeikan', location='Jeddah')
    p3 = Publisher.objects.create(name='Oxford Press', location='London')

    a1 = Author.objects.create(name='Ali Al-Faifi', DOB=datetime.date(1980, 5, 20))
    a2 = Author.objects.create(name='Robert Martin', DOB=datetime.date(1952, 1, 1))
    a3 = Author.objects.create(name='J. Humble', DOB=datetime.date(1975, 3, 15))
    a4 = Author.objects.create(name='Mariam Alharbi', DOB=datetime.date(2000, 1, 1))

    b1 = Book.objects.create(title='Clean Code', price=150.0, quantity=10,pubdate=datetime.datetime(2023, 1, 10), rating=5, publisher=p1)
    b1.authors.add(a2)

    b2 = Book.objects.create(title='Continuous Delivery', price=120.0, quantity=5, 
                             pubdate=datetime.datetime(2022, 5, 20), rating=4, publisher=p2)
    b2.authors.add(a2, a3)

    b3 = Book.objects.create(title='Python Basics', price=45.0, quantity=50, pubdate=datetime.datetime(2024, 2, 15), rating=3, publisher=p3)
    b3.authors.add(a4)

    b4 = Book.objects.create(title='Django Web Tech', price=85.0, quantity=20, pubdate=datetime.datetime(2024, 4, 1), rating=5, publisher=p1)
    b4.authors.add(a1, a4)

    b5 = Book.objects.create(title='Old Java Guide', price=30.0, quantity=2, pubdate=datetime.datetime(2015, 11, 30), rating=2, publisher=p2)
    b5.authors.add(a2)

    return render(request, 'bookmodule/tables.html')

@login_required(login_url='books.lab12.login')
def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        
        books = __getBooksList()
        newBooks = []
        
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): contained = True
            if not contained and isAuthor and string in item['author'].lower(): contained = True
            
            if contained: newBooks.append(item)
        return render(request, 'bookmodule/bookList.html', {'books': newBooks})
    
    return render(request, 'bookmodule/search.html')

@login_required(login_url='books.lab12.login')
def __getBooksList():
    book1 = {'id':12344321, 'title':'الرجل النبيل', 'author':'علي جابرالفيفي'}
    book2 = {'id':56788765,'title':'سوار امي', 'author':'علي جابر الفيفي'}
    book3 = {'id':43211234, 'title':'مختصر السيرة النبوية', 'author':'محمد الصوياني'}
    return [book1, book2, book3]

@login_required(login_url='books.lab12.login')
def simple_query(request): 
    mybooks=Book.objects.filter(title__icontains='quis') # <- multiple objects 
    return render(request, 'bookmodule/bookList.html', {'books':mybooks}) 

@login_required(login_url='books.lab12.login')
def lookup_query(request): 
    mybooks=books=Book.objects.filter(author__isnull = False).filter(title__icontains='and').filter(edition__gte = 2).exclude(price__lte = 100)[:10] 
    if len(mybooks)>=1: 
        return render(request, 'bookmodule/bookList.html', {'books':mybooks}) 
    else: 
        return render(request, 'bookmodule/index.html') 

@login_required(login_url='books.lab12.login')
def task1_view(request):
    mybooks = Book.objects.filter(Q(price__lte=50))
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

@login_required(login_url='books.lab12.login')
def task2_view(request):
    mybooks = Book.objects.filter(
        Q(edition__gt=2) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

@login_required(login_url='books.lab12.login')
def task3_view(request):
    mybooks = Book.objects.filter(
        ~Q(edition__gt=2) & (~Q(title__icontains='qu') | ~Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

@login_required(login_url='books.lab12.login')
def task4_view(request):
    mybooks = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

@login_required(login_url='books.lab12.login')
def task5_view(request):
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/Lab8_task5.html', {'stats': stats})


@login_required(login_url='books.lab12.login')
def add_students_data(request):
    cities = ['Buraydah', 'Riyadh', 'Jeddah', 'Dammam', 'Unaizah']
    city_objs = [Address.objects.get_or_create(city=c)[0] for c in cities]

    first_names = ['Mariam', 'Sara', 'Noura', 'Hessa', 'Reem', 'Ahmad', 'Ali', 'Omar']
    last_names = ['Alharbi', 'Al-Otaibi', 'Al-Mutairi', 'Al-Shammari', 'Al-Hamid']

    for _ in range(100):
        full_name = f"{random.choice(first_names)} {random.choice(last_names)}"
        random_age = random.randint(18, 25)
        random_city = random.choice(city_objs)
        
        Student.objects.create(
            name=full_name,
            age=random_age,
            address=random_city
        )

    return HttpResponse("Done")

@login_required(login_url='books.lab12.login')
def add_students_data2(request):
    cities = ['Buraydah', 'Riyadh', 'Jeddah', 'Dammam']
    addr_objs = []
    for c in cities:
        obj, created = Address2.objects.get_or_create(city=c)
        addr_objs.append(obj)

    s1, created = Student2.objects.get_or_create(name="Mariam Alharbi", age=22)
    s1.addresses.add(addr_objs[0], addr_objs[1])

    s2, created = Student2.objects.get_or_create(name="Sara Al-Otaibi", age=21)
    s2.addresses.add(addr_objs[1], addr_objs[2], addr_objs[3])

    s3, created = Student2.objects.get_or_create(name="Noura Al-Mutairi", age=23)
    s3.addresses.add(addr_objs[0])

    return HttpResponse("Done")


@login_required(login_url='books.lab12.login')
def student_count_by_city(request):
    cities = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'bookmodule/city_students.html', {'cities': cities})


@login_required(login_url='books.lab12.login')
def import_books_from_csv(request):
    file_path = os.path.join(settings.BASE_DIR, 'books_data.csv')
    
    if not os.path.exists(file_path):
        return HttpResponse("خطأ: ملف 'books_data.csv' غير موجود في مجلد المشروع الرئيسي.")

    all_publishers = list(Publisher.objects.all())
    all_authors = list(Author.objects.all())

    if not all_publishers or not all_authors:
        return HttpResponse("خطأ: يجب أن يكون لديك ناشرون ومؤلفون في قاعدة البيانات أولاً.")

    count = 0
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            random_publisher = random.choice(all_publishers)
            random_author = random.choice(all_authors)

            book = Book.objects.create(
                title=row['title'],
                price=int(row['price']),
                quantity=int(row['quantity']),
                pubdate=parser.parse(row['pubdate']),
                rating=float(row['rating']),
                publisher=random_publisher
            )
            
            book.authors.add(random_author)
            
            if count % 3 == 0:
                another_author = random.choice(all_authors)
                if another_author != random_author:
                    book.authors.add(another_author)
                    
            count += 1

    return HttpResponse(f"Done")

@login_required(login_url='books.lab12.login')
def lab9_task1(request):
    total_quantity = Book.objects.aggregate(total=Sum('quantity'))['total']
    books = Book.objects.all()
    
    if total_quantity and total_quantity > 0:
        for book in books:
            book.availability_percentage = (book.quantity / total_quantity) * 100
    else:
        for book in books:
            book.availability_percentage = 0

    return render(request, 'bookmodule/lab9_task1.html', {
        'books': books,
        'total_quantity': total_quantity
    })


@login_required(login_url='books.lab12.login')
def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})


@login_required(login_url='books.lab12.login')
def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_book_date=Min('book__pubdate'))
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})


@login_required(login_url='books.lab12.login')
def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )
    
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})


@login_required(login_url='books.lab12.login')
def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=Q(book__rating__gte=4))
    )
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})


@login_required(login_url='books.lab12.login')
def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books_count=Count(
            'book', 
            filter=Q(book__price__gt=50) & Q(book__quantity__lt=5) & Q(book__quantity__gte=1)
        )
    )
    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})




#lab 10

# Task 1
@login_required(login_url='books.lab12.login')
def lab9_p1_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_p1_list.html', {'books': books})

# Task 2
@login_required(login_url='books.lab12.login')
def lab9_p1_addbook(request):
    if request.method == 'POST':
        t = request.POST.get('title')
        p = request.POST.get('price')
        q = request.POST.get('quantity')
        pd = request.POST.get('pubdate')
        rt = request.POST.get('rating')
        pub_id = request.POST.get('publisher') 
        publisher = Publisher.objects.get(id=pub_id)
        
        Book.objects.create(title=t, price=p, quantity=q, pubdate=pd, rating=rt, publisher=publisher)
        return redirect('lab9_p1_list')
    
    publishers = Publisher.objects.all()
    return render(request, 'bookmodule/lab9_p1_add.html', {'publishers': publishers})

# Task 3
@login_required(login_url='books.lab12.login')
def lab9_p1_editbook(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.price = request.POST.get('price')
        book.quantity = request.POST.get('quantity')
        book.pubdate = request.POST.get('pubdate')
        book.rating = request.POST.get('rating')
        pub_id = request.POST.get('publisher')
        book.publisher = Publisher.objects.get(id=pub_id)
        book.save()
        return redirect('lab9_p1_list')
        
    publishers = Publisher.objects.all()
    return render(request, 'bookmodule/lab9_p1_edit.html', {'book': book, 'publishers': publishers})

# Task 4
@login_required(login_url='books.lab12.login')
def lab9_p1_deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('lab9_p1_list')






# Task 1.2
@login_required(login_url='books.lab12.login')
def lab9_p2_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_p2_list.html', {'books': books})

# Task 2.2
@login_required(login_url='books.lab12.login')
def lab9_p2_addbook(request):
    form = BookForm()
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lab9_p2_list')
    return render(request, 'bookmodule/lab9_p2_add.html', {'form': form})

# Task 3.2
@login_required(login_url='books.lab12.login')
def lab9_p2_editbook(request, id):
    book = get_object_or_404(Book, id=id)
    form = BookForm(instance=book)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('lab9_p2_list')
    return render(request, 'bookmodule/lab9_p2_edit.html', {'form': form})

# Task 4.2
@login_required(login_url='books.lab12.login')
def lab9_p2_deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('lab9_p2_list')


#lab 11
# Task 1
#add
@login_required(login_url='books.lab12.login')
def student_list(request):
    students = Student.objects.all()
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('books.lab11.task1')
    return render(request, 'bookmodule/lab11_task1.html', {'students': students, 'form': form})

# update
@login_required(login_url='books.lab12.login')
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(instance=student)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('books.lab11.task1')
    return render(request, 'bookmodule/lab11_task1_update.html', {'form': form})

# delete 
@login_required(login_url='books.lab12.login')
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('books.lab11.task1')

# Task 2
# add
@login_required(login_url='books.lab12.login')
def lab11_task2_list(request):
    students = Student2.objects.all()
    form = Student2Form()
    if request.method == 'POST':
        form = Student2Form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lab11_task2_list')
    return render(request, 'bookmodule/lab11_task2.html', {'students': students, 'form': form})

# update
@login_required(login_url='books.lab12.login')
def lab11_task2_update(request, pk):
    student = get_object_or_404(Student2, pk=pk)
    form = Student2Form(instance=student)
    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('lab11_task2_list')
    return render(request, 'bookmodule/lab11_task2_update.html', {'form': form})

# delete 
@login_required(login_url='books.lab12.login')
def lab11_task2_delete(request, pk):
    student = get_object_or_404(Student2, pk=pk)
    student.delete()
    return redirect('lab11_task2_list')


# Task 3
@login_required(login_url='books.lab12.login')
def upload_cover(request):
    if request.method == 'POST':
        form = BookCoverForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('books.lab11.task3.list')
    else:
        form = BookCoverForm()
    return render(request, 'bookmodule/upload_cover.html', {'form': form})

@login_required(login_url='books.lab12.login')
def cover_list(request):
    covers = BookCover.objects.all()
    return render(request, 'bookmodule/cover_list.html', {'covers': covers})


# Task 1: Register
def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Sign in successful. You can now log in.') # Task 5
            return redirect('books.lab12.login')
        else:
            messages.error(request, 'Registration failed. Please verify your information.') # Task 5
    else:
        form = UserCreationForm()
    return render(request, 'usermodule/lab12_register.html', {'form': form})

# Task 2: Login
def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Login successfully') # Task 5
            return redirect('books.lab11.task1') 
        else:
            messages.error(request, 'Incorrect username or password') # Task 5
    else:
        form = AuthenticationForm()
    return render(request, 'usermodule/lab12_login.html', {'form': form})

# Task 4: Logout
def logout_user(request):
    logout(request)
    messages.success(request, 'Log out successfully') # Task 5
    return redirect('books.lab12.login')
