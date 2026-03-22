from django.shortcuts import render
from.models import book
from django.db.models import Avg, Min, Max

# Create your views here.
def index(request):
    books = book.objects.all()
    total= books.count()
    agr = books.aggregate(Avg('rating'),Max('rating'),Min('rating'))
    return render(request,'bookslist/index.html',{'books':books,'total':total,'avg':agr})

def book_details(request,slug):
    book1 = book.objects.get(slug=slug)
    nameing = "narayana reddy"
    return render(request,'bookslist/book_details.html',{'book1':book1},{"vpk":nameing})