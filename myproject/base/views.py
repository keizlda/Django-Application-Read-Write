from django.http import HttpResponse
from .models import SampleTb


def add(request):
    SampleTb.objects.create(text="Hello from Django!")
    return HttpResponse("Record added successfully!")


def show(request):
    records = SampleTb.objects.all()

    output = ""
    for r in records:
        output += r.text + "<br>"

    return HttpResponse(output)