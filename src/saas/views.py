from django.shortcuts import render
from visits.models import PageVisits


def appHome(request):
    qs = PageVisits.objects.all()
    title = "new title"
    my_context = {
        "page_title":title,
        "qscount":qs.count()
    }
    PageVisits.objects.create(  )
    return render(request, "base.html", my_context)
    