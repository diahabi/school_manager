from django.shortcuts import render

def home(request):
    return render(request, 'students/home.html')

def student_list(request):
    students = [
        {'nom': 'Diallo', 'prenom': 'Aminata', 'classe': 'L2 Informatique'},
        {'nom': 'Fall', 'prenom': 'Moussa', 'classe': 'L1 Mathématiques'},
        {'nom': 'Ndiaye', 'prenom': 'Fatou', 'classe': 'L3 Physique'},
    ]
    return render(request, 'students/list.html', {'students': students})