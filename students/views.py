from django.http import HttpResponse
def home(request):
    return HttpResponse("Bienvenue dans school Manager !")
def students_list(request):
    return HttpResponse("Liste des etudiants")
def students_detail(request, id):
    return HttpResponse(f"Détail de l'etudiant {id}")
def teacher_list(request):
    return HttpResponse("Liste des enseignants")
def about(request):
    return HttpResponse("school Manager est une application de gestion scolaire.")
