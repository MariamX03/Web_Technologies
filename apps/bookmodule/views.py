from django.shortcuts import render
from django.http import HttpResponse
from .models import Book, Address, Student
from django.db.models import Q, Sum, Avg, Max, Min, Count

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
    mybook = Book(title='me and my brother', author='J.Humble', price=120.0, edition=3)
    mybook.save()
    
    Book.objects.create(title='Clean Code', author='Robert Martin', price=20.0, edition=2)
    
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
    city1, created = Address.objects.get_or_create(city='Buraydah')
    city2, created = Address.objects.get_or_create(city='Riyadh')
    
    Student.objects.create(name='Student 1', age=20, address=city1)
    Student.objects.create(name='Student 2', age=20, address=city2)
    Student.objects.create(name='Student 3', age=20, address=city2)
    Student.objects.create(name='Student 4', age=20, address=city1)
    Student.objects.create(name='Student 5', age=20, address=city1)
    
    return HttpResponse("تمت الإضافة")



def student_count_by_city(request):
    cities = Address.objects.annotate(num_students=Count('student'))
    return render(request, 'bookmodule/city_students.html', {'cities': cities})