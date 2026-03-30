from django.urls import path 
from . import views
urlpatterns = [
    path('', views.index, name= "books.index"),
    path('list_books/', views.list_books, name= "books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),

    path('html5/links/', views.links_view),
    path('html5/text/formatting/', views.formatting_view),
    path('html5/listing/', views.listing_view),
    path('html5/tables/', views.tables_view),

    path('search', views.search, name="search"),
]