from django.contrib import admin
from django.db.models import Sum

from .models import (
    Department,
    StudentID,
    Student,
    Subject,
    SubjectMarks,
    ReportCard,
)

admin.site.register(Department)
admin.site.register(StudentID)
admin.site.register(Student)
admin.site.register(Subject)


class SubjectMarkAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'marks']


admin.site.register(SubjectMarks, SubjectMarkAdmin)


class ReportCardAdmin(admin.ModelAdmin):
    list_display = ['student', 'student_rank', 'total_marks', 'date_of_report_card_generation']
    ordering=['student_rank']

    def total_marks(self, obj):
        subject_marks = SubjectMarks.objects.filter(student=obj.student)
        result = subject_marks.aggregate(total=Sum('marks'))
        return result['total'] or 0

    total_marks.short_description = "Total Marks"


admin.site.register(ReportCard, ReportCardAdmin)
