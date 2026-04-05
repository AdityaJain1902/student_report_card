from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q, Sum

from .models import Student, SubjectMarks


def get_students(request):
    queryset = Student.objects.select_related('department').all()

    search = request.GET.get('search')
    if search:
        queryset = queryset.filter(
            Q(student_name__icontains=search) |
            Q(student_email__icontains=search) |
            Q(student_id__student_id__icontains=search) |
            Q(department__department__icontains=search) |
            Q(student_age__icontains=search)
        )

    paginator = Paginator(queryset, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request, 'report/students.html', {
        'queryset': page_obj,
        'search': search,
    })  
from .models import Student, SubjectMarks, ReportCard


def see_marks(request, student_id):
    queryset = SubjectMarks.objects.select_related(
        'student',
        'subject'
    ).filter(
        student__student_id__student_id=student_id
    )

    student = queryset.first().student

    total_marks = queryset.aggregate(total_marks=Sum('marks'))

    # 🔥 FIX: explicitly get latest report card
    report_card = (
        ReportCard.objects
        .filter(student=student)
        .order_by('-date_of_report_card_generation')
        .first()
    )

    paginator = Paginator(queryset, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    return render(request, 'report/see_marks.html', {
        'queryset': page_obj,
        'total_marks': total_marks,
        'report_card': report_card,
    })