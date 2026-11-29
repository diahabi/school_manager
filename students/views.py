from django.shortcuts import render,get_object_or_404
from .models import Student

def home(request):
    return render(request, "students/home.html", {
        "school_name": "Lycée d'Excellence de Dakar",
        "nb_students": Student.objects.count(),
    })


def student_list(request):
    q = request.GET.get('q', '')
    if q:
        students = Student.objects.filter(first_name__icontains=q) | Student.objects.filter(last_name__icontains=q)
    else:
        students = Student.objects.all()
    return render(request, 'students/list.html', {'students': students, 'q': q})

def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, "students/detail.html", {"student": student}) 