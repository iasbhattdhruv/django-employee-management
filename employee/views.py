from django.db.models import Sum, Count
from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee


# =========================
# CREATE EMPLOYEE
# =========================
def create_employee(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        salary = request.POST.get("salary")
        post = request.POST.get("post")
        experience = request.POST.get("experience")
        join_date = request.POST.get("join_date")

        Employee.objects.create(
            name=name,
            age=age,
            salary=salary,
            post=post,
            experience=experience,
            join_date=join_date
        )

        return redirect("employee_list")

    return render(request, "employee/create_employee.html")


# =========================
# LIST EMPLOYEES + SORTING
# =========================
def employee_list(request):
    sort_order = request.GET.get("sort")

    if sort_order == "asc":
        employees = Employee.objects.all().order_by("salary")
    elif sort_order == "desc":
        employees = Employee.objects.all().order_by("-salary")
    else:
        employees = Employee.objects.all()

    return render(request, "employee/employee_list.html", {
        "employees": employees
    })


# =========================
# UPDATE EMPLOYEE
# =========================
def update_employee(request, id):
    employee = get_object_or_404(Employee, id=id)

    if request.method == "POST":
        employee.name = request.POST.get("name")
        employee.age = request.POST.get("age")
        employee.salary = request.POST.get("salary")
        employee.post = request.POST.get("post")
        employee.experience = request.POST.get("experience")
        employee.join_date = request.POST.get("join_date")
        employee.save()

        return redirect("employee_list")

    return render(request, "employee/update_employee.html", {
        "employee": employee
    })


# =========================
# DELETE EMPLOYEE
# =========================
def delete_employee(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    return redirect("employee_list")
from django.db.models import Sum, Avg
from .models import Employee

def dashboard(request):
    employees = Employee.objects.all()
    total_employees = employees.count()
    total_salary = employees.aggregate(Sum('salary'))['salary__sum'] or 0
    avg_salary = employees.aggregate(Avg('salary'))['salary__avg'] or 0

    context = {
        'total_employees': total_employees,
        'total_salary': total_salary,
        'avg_salary': round(avg_salary, 2)
    }

    return render(request, 'employee/dashboard.html', context)
def dashboard(request):
    from .models import Employee

    # Total employees
    total_employees = Employee.objects.count()

    # Department wise employee count
    dept_counts = Employee.objects.values('department') \
        .annotate(total=Count('id')) \
        .order_by('department')

    # Department wise total salary
    dept_salary = Employee.objects.values('department') \
        .annotate(total_salary=Sum('salary')) \
        .order_by('department')

    context = {
        'total_employees': total_employees,
        'dept_counts': dept_counts,
        'dept_salary': dept_salary,
    }

    return render(request, 'employee/dashboard.html', context)