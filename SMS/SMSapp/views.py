from django.shortcuts import render, redirect
from .models import Student

def student_list(request):
    data = Student.objects.all()
    return render(request, 'SMS/list.html',{'data': data}) 

def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            SL = request.POST['SL'],
            Name = request.POST['Name'],
            Class = request.POST['Class'],
            Academic_Year = request.POST['Academic_Year'],
            Admission_ID = request.POST['Admission_ID'],
            Admission_Date = request.POST['Admission_Date']
        )
        return redirect('student_list')
    return render(request,'SMS/add.html')

def delete_student(request, id):
    stu = Student.objects.get(id=id)
    stu.delete()
    return redirect('student_list')

def update_student(request, id):
    stu = Student.objects.get(id=id)

    if request.method == 'POST':
        stu.SL = request.POST['SL']
        stu.Name = request.POST['Name']
        stu.Class = request.POST['Class']
        stu.Academic_Year = request.POST['Academic_Year']
        stu.Admission_ID = request.POST['Admission_ID']
        stu.Admission_Date = request.POST['Admission_Date']     
        stu.save()
        return redirect('student_list')
    return render(request, 'SMS/update.html', {'stu' : stu})