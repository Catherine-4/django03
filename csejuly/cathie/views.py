from django.shortcuts import render,redirect
from cathie.models import Student
# Create your views here.
def home(request):
    all_students = Student.objects.all()
    context ={
        'students': all_students
    }
    return render(request, 'home.html', context)

def addpage(request):
    if request.method =='POST':
        form_data = request.POST
        s_student_id = form_data.get('student_id')
        s_name = form_data.get('name')
        s_date = form_data.get('date')
        s_course_unit = form_data.get('course_unit')
        s_status = form_data.get('status')

        new_task = Student()
        new_task.student_id = s_student_id
        new_task.name = s_name
        new_task.date = s_date
        new_task.course_unit = s_course_unit
        new_task.status = s_status
        new_task.save()

        return redirect('/')
    return render(request, 'add.html')    

def editpage(request, task_id):
    task_to_edit = Student.objects.get(id=task_id)
    if request.method =='POST':
        form_data = request.POST
        s_student_id = form_data.get('student_id')
        s_name = form_data.get('name')
        s_date = form_data.get('date')
        s_course_unit = form_data.get('course_unit')
        s_status = form_data.get('status')

        task_to_edit = Student()
        task_to_edit.student_id = s_student_id
        task_to_edit.name = s_name
        task_to_edit.date = s_date
        task_to_edit.course_unit = s_course_unit
        task_to_edit.status = s_status
        task_to_edit.save()
        return redirect('/view/' +str(task_to_edit.id))

    context ={
        'selected': task_to_edit
    }
    return render(request, 'edit.html', context)

def  viewSingleTask(request, task_id):
    selected = Student.objects.get(id= task_id)
    context ={
         'selected': selected
     }
    # print(task_id)
    return render(request, 'view.html', context)

def updatestatus(request, task_id):
    task_to_update = Student.objects.get(id=task_id)
    if request.method =='POST':
        form_data = request.POST
        new_status = form_data.get('status')
        task_to_update.status = new_status
        task_to_update.save()
        return redirect('/view/'+str(task_to_update.id))
    context ={
        'selected': task_to_update
    }
    return render(request, 'update.html', context)

def deletetask(request, task_id):
    task_to_delete = Student.objects.get(id=task_id)
    task_to_delete.delete()
    return redirect('/')
