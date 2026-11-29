from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>Bienvenue dans School Manager</h1>
        <ul>
            <li><a href="/students/">Liste des etudiants</a></li>
            <li><a href="/teachers/">Liste des enseignants</a></li>
            <li><a href="/courses/">Liste des cours</a></li>
            <li><a href="/about/">Presentation de l'ecole</a></li>
        </ul>
    """)

def student_list(request):
    return HttpResponse("Liste des etudiants")

def student_detail(request, id):
    return HttpResponse(f"Detail de l'etudiant {id}")

def teacher_list(request):
    return HttpResponse("Liste des enseignants")

def about(request):
    return HttpResponse("Presentation de l'ecole")

def course_list(request):
    return HttpResponse("Liste des cours")
