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
    path('lab8/add_data2/', views.add_students_data2),
    path('lab8/task7/', views.student_count_by_city, name='books.lab8.task7'),
    
    path('import_csv/', views.import_books_from_csv),

    path('lab9/task1/', views.lab9_task1, name='books.lab9.task1'),
    path('lab9/task2/', views.lab9_task2, name='books.lab9.task2'),
    path('lab9/task3/', views.lab9_task3, name='books.lab9.task3'),
    path('lab9/task4/', views.lab9_task4, name='books.lab9.task4'),
    path('lab9/task5/', views.lab9_task5, name='books.lab9.task5'),
    path('lab9/task6/', views.lab9_task6, name='books.lab9.task6'),

    # Part 1
    path('lab9_part1/listbooks', views.lab9_p1_listbooks, name='lab9_p1_list'),
    path('lab9_part1/addbook', views.lab9_p1_addbook, name='lab9_p1_add'),
    path('lab9_part1/editbook/<int:id>', views.lab9_p1_editbook, name='lab9_p1_edit'),
    path('lab9_part1/deletebook/<int:id>', views.lab9_p1_deletebook, name='lab9_p1_delete'),

    # Part 2
    path('lab9_part2/listbooks', views.lab9_p2_listbooks, name='lab9_p2_list'),
    path('lab9_part2/addbook', views.lab9_p2_addbook, name='lab9_p2_add'),
    path('lab9_part2/editbook/<int:id>', views.lab9_p2_editbook, name='lab9_p2_edit'),
    path('lab9_part2/deletebook/<int:id>', views.lab9_p2_deletebook, name='lab9_p2_delete'),

    path('lab11/task1/', views.student_list, name='books.lab11.task1'),
    path('lab11/task1/update/<int:pk>/', views.student_update, name='books.lab11.task1_update'),
    path('lab11/task1/delete/<int:pk>/', views.student_delete, name='books.lab11.task1_delete'),

    path('lab11/task2/', views.lab11_task2_list, name='lab11_task2_list'),
    path('lab11/task2/update/<int:pk>/', views.lab11_task2_update, name='lab11_task2_update'),
    path('lab11/task2/delete/<int:pk>/', views.lab11_task2_delete, name='lab11_task2_delete'),

    path('lab11/task3/upload/', views.upload_cover, name='books.lab11.task3.upload'),
    path('lab11/task3/list/', views.cover_list, name='books.lab11.task3.list'),

    path('users/register', views.register_user, name='books.lab12.register'),
    path('users/login', views.login_user, name='books.lab12.login'),
    path('users/logout', views.logout_user, name='books.lab12.logout'),
]
