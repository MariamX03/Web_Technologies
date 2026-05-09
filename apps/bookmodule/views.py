from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Address, Student, Publisher, Author, Book, Student2, Address2
from django.db.models import Q, Sum, Avg, Max, Min, Count
import datetime
import os, csv, random
from django.conf import settings
from dateutil import parser
from django import forms
from .Form import BookForm

def index(request):
    return render(request, "bookmodule/index.html")
 
def list_books(request):
    return render(request, 'bookmodule/list_books.html')
 
def viewbook(request, bookId):
    return render(request, 'bookmodule/one_book.html')
 
def aboutus(request):
    return render(request, 'bookmodule/aboutus.html')



def viewbook(request, bookId):
    book1 = {'id':123, 'title':'Continuous Delivery', 'author':'J.Humble and D.Farley'}
    book2 = {'id':456, 'title':'Secrets of Reverse Engineering', 'author':'E. Eilam'}
    targetBook = None
    if book1['id'] == bookId: targetBook = book1
    if book2['id'] == bookId: targetBook = book2
    context = {'book':targetBook} 
    return render(request, 'bookmodule/show.html', context)


def links_view(request):
    return render(request, 'bookmodule/links.html')

def formatting_view(request):
    return render(request, 'bookmodule/formatting.html')

def listing_view(request):
    return render(request, 'bookmodule/listing.html')

def tables_view(request):
    # 1. تنظيف البيانات القديمة (اختياري لضمان عدم التكرار كلما حدثتِ الصفحة)
    Book.objects.all().delete()
    Author.objects.all().delete()
    Publisher.objects.all().delete()

    # 2. إنشاء ناشرين من مناطق مختلفة
    p1 = Publisher.objects.create(name='Jarir Bookstore', location='Riyadh')
    p2 = Publisher.objects.create(name='Obeikan', location='Jeddah')
    p3 = Publisher.objects.create(name='Oxford Press', location='London')

    # 3. إنشاء مؤلفين بتواريخ ميلاد مختلفة
    a1 = Author.objects.create(name='Ali Al-Faifi', DOB=datetime.date(1980, 5, 20))
    a2 = Author.objects.create(name='Robert Martin', DOB=datetime.date(1952, 1, 1))
    a3 = Author.objects.create(name='J. Humble', DOB=datetime.date(1975, 3, 15))
    a4 = Author.objects.create(name='Mariam Alharbi', DOB=datetime.date(2000, 1, 1))

    # 4. إنشاء مجموعة متنوعة من الكتب
    # كتاب 1: سعر مرتفع، تقييم عالٍ، ناشر جرير
    b1 = Book.objects.create(title='Clean Code', price=150.0, quantity=10, 
                             pubdate=datetime.datetime(2023, 1, 10), rating=5, publisher=p1)
    b1.authors.add(a2)

    # كتاب 2: سعر متوسط، مؤلفين اثنين، ناشر العبيكان
    b2 = Book.objects.create(title='Continuous Delivery', price=120.0, quantity=5, 
                             pubdate=datetime.datetime(2022, 5, 20), rating=4, publisher=p2)
    b2.authors.add(a2, a3)

    # كتاب 3: سعر رخيص، كمية كبيرة، ناشر أكسفورد
    b3 = Book.objects.create(title='Python Basics', price=45.0, quantity=50, 
                             pubdate=datetime.datetime(2024, 2, 15), rating=3, publisher=p3)
    b3.authors.add(a4)

    # كتاب 4: كتاب تقني متقدم، سعر متوسط
    b4 = Book.objects.create(title='Django Web Tech', price=85.0, quantity=20, 
                             pubdate=datetime.datetime(2024, 4, 1), rating=5, publisher=p1)
    b4.authors.add(a1, a4)

    # كتاب 5: طبعة قديمة وسعر رخيص جداً
    b5 = Book.objects.create(title='Old Java Guide', price=30.0, quantity=2, 
                             pubdate=datetime.datetime(2015, 11, 30), rating=2, publisher=p2)
    b5.authors.add(a2)

    return render(request, 'bookmodule/tables.html')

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

def __getBooksList():
    book1 = {'id':12344321, 'title':'الرجل النبيل', 'author':'علي جابرالفيفي'}
    book2 = {'id':56788765,'title':'سوار امي', 'author':'علي جابر الفيفي'}
    book3 = {'id':43211234, 'title':'مختصر السيرة النبوية', 'author':'محمد الصوياني'}
    return [book1, book2, book3]


def simple_query(request): 
    mybooks=Book.objects.filter(title__icontains='quis') # <- multiple objects 
    return render(request, 'bookmodule/bookList.html', {'books':mybooks}) 


def lookup_query(request): 
    mybooks=books=Book.objects.filter(author__isnull = False).filter(title__icontains='and').filter(edition__gte = 2).exclude(price__lte = 100)[:10] 
    if len(mybooks)>=1: 
        return render(request, 'bookmodule/bookList.html', {'books':mybooks}) 
    else: 
        return render(request, 'bookmodule/index.html') 


def task1_view(request):
    # للبحث عن الكتب اللي سعرها أقل من أو يساوي 50
    mybooks = Book.objects.filter(Q(price__lte=50))
    
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def task2_view(request):
    # الشروط المطلوبة:
    # 1. (الطبعة أكبر من 2) - شرط إجباري
    # 2. (title يحتوي 'qu') OR (author يحتوي 'qu') - أحد هذين الشرطين
    mybooks = Book.objects.filter(
        Q(edition__gt=2) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def task3_view(request):
    # الشروط المطلوبة (العكس)
    mybooks = Book.objects.filter(
        ~Q(edition__gt=2) & (~Q(title__icontains='qu') | ~Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def task4_view(request):
    # ترتيب الكتب حسب العنوان تصاعدياً
    mybooks = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})


def task5_view(request):
    # حساب الإحصائيات لجميع الكتب
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/Lab8_task5.html', {'stats': stats})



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


def student_count_by_city(request):
    cities = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'bookmodule/city_students.html', {'cities': cities})


def import_books_from_csv(request):
    # 1. تحديد مسار ملف الـ CSV (يجب أن يكون بجانب ملف manage.py)
    file_path = os.path.join(settings.BASE_DIR, 'books_data.csv')
    
    if not os.path.exists(file_path):
        return HttpResponse("خطأ: ملف 'books_data.csv' غير موجود في مجلد المشروع الرئيسي.")

    # 2. جلب كل الناشرين والمؤلفين الموجودين في قاعدة البيانات حالياً
    all_publishers = list(Publisher.objects.all())
    all_authors = list(Author.objects.all())

    if not all_publishers or not all_authors:
        return HttpResponse("خطأ: يجب أن يكون لديك ناشرون ومؤلفون في قاعدة البيانات أولاً.")

    count = 0
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            # اختيار ناشر عشوائي ومؤلف عشوائي لكل كتاب
            random_publisher = random.choice(all_publishers)
            random_author = random.choice(all_authors)

            # إنشاء الكتاب بناءً على أعمدة ملف CSV
            book = Book.objects.create(
                title=row['title'],
                price=int(row['price']),
                quantity=int(row['quantity']),
                pubdate=parser.parse(row['pubdate']),
                rating=float(row['rating']),
                publisher=random_publisher
            )
            
            # ربط الكتاب بالمؤلف (علاقة Many-to-Many)
            book.authors.add(random_author)
            
            # (اختياري) إضافة مؤلف ثانٍ عشوائي لبعض الكتب لزيادة تنوع البيانات
            if count % 3 == 0:
                another_author = random.choice(all_authors)
                if another_author != random_author:
                    book.authors.add(another_author)
                    
            count += 1

    return HttpResponse(f"Done")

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


def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    
    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})


def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_book_date=Min('book__pubdate'))
    
    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )
    
    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})


def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=Q(book__rating__gte=4))
    )
    
    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})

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
def lab9_p1_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_p1_list.html', {'books': books})

# Task 2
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
def lab9_p1_deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('lab9_p1_list')






# Task 1.2
def lab9_p2_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_p2_list.html', {'books': books})

# Task 2.2
def lab9_p2_addbook(request):
    form = BookForm()
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lab9_p2_list')
    return render(request, 'bookmodule/lab9_p2_add.html', {'form': form})

# Task 3.2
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
def lab9_p2_deletebook(request, id):
    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('lab9_p2_list')