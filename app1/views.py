from django.shortcuts import render

# Create your views here.
def index_view(request):
    return render(request,'app1/index.html')
def student_view(request):
    student=[
          {"roll_no": 1, "name": "Amit", "marks": 85},
          {"roll_no": 2, "name": "Priya", "marks": 90},
          {"roll_no": 3, "name": "Rahul", "marks": 78},
          {"roll_no": 4, "name": "Sneha", "marks": 88},
          {"roll_no": 5, "name": "Divya", "marks": 92},
    ]
    context={'data':student}
    return render(request,'app1/student.html',context)
def ipl_teams_view(request):
    ipl_teams = [
        {"team_name": "Chennai Super Kings", "player_name": "MS Dhoni"},
        {"team_name": "Mumbai Indians", "player_name": "Rohit Sharma"},
        {"team_name": "Royal Challengers Bengaluru", "player_name": "Virat Kohli"},
        {"team_name": "Kolkata Knight Riders", "player_name": "Shreyas Iyer"},
        {"team_name": "Rajasthan Royals", "player_name": "Sanju Samson"},
    ]
    context={'data1':ipl_teams}
    return render(request, 'app1/player.html',context)
                  



