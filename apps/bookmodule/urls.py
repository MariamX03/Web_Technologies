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
]