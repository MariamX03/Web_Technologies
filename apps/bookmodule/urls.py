from django.urls import path 
from . import views
urlpatterns = [
    path('', views.index, name= "books.index"),
    path('list_books/', views.list_books, name= "books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),

    path('links/', views.links_view),
    path('text/formatting/', views.formatting_view),
    path('listing/', views.listing_view),
    path('tables/', views.tables_view),

    path('search/', views.search, name="search"),

    path('simple/query/', views.simple_query, name='books.simple_query'),
    path('complex/query/', views.lookup_query, name='books.lookup_query'),

    path('lab8/task1/', views.task1_view, name='books.lab8.task1'),
    path('lab8/task2/', views.task2_view, name='books.lab8.task2'),
    path('lab8/task3/', views.task3_view, name='books.lab8.task3'),
    path('lab8/task4/', views.task4_view, name='books.lab8.task4'),
    path('lab8/task5/', views.task5_view, name='books.lab8.task5'),

    path('lab8/add_data/', views.add_students_data),
    path('lab8/task7/', views.student_count_by_city, name='books.lab8.task7'),
    
    path('import_csv/', views.import_books_from_csv),

    path('lab9/task1/', views.lab9_task1, name='books.lab9.task1'),
    path('lab9/task2/', views.lab9_task2, name='books.lab9.task2'),
    path('lab9/task3/', views.lab9_task3, name='books.lab9.task3'),
    path('lab9/task4/', views.lab9_task4, name='books.lab9.task4'),
    path('lab9/task5/', views.lab9_task5, name='books.lab9.task5'),
    path('lab9/task6/', views.lab9_task6, name='books.lab9.task6'),

]
