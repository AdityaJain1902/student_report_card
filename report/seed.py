from faker import Faker
import random
from .models import Department, Student, StudentID,Subject, SubjectMarks,ReportCard
from django.db.models import Sum

def create_subject_marks():
    try:
        students = Student.objects.all()
        subjects = Subject.objects.all()

        if not students or not subjects:
            print("❌ Students or Subjects missing.")
            return

        for student in students:
            for subject in subjects:
                SubjectMarks.objects.get_or_create(
                    student=student,
                    subject=subject,
                    defaults={
                        "marks": random.randint(0, 100)
                    }
                )

        print("✅ Subject marks created successfully")

    except Exception as e:
        print("❌ Error:", e)

fake = Faker()

def seed_db(n=10) -> None:
    try:
        departments = list(Department.objects.all())

        if not departments:
            print("❌ No departments found. Please create departments first.")
            return

        for _ in range(n):
            student_id_obj = StudentID.objects.create(
                student_id=f"STU-{random.randint(1000, 9999)}"
            )

            Student.objects.create(
                department=random.choice(departments),
                student_id=student_id_obj,
                student_name=fake.name(),
                student_email=fake.unique.email(),
                student_age=random.randint(18, 30),
                student_address=fake.address(),
            )

        print(f"✅ {n} students created successfully")

    except Exception as e:
        print("❌ Error while seeding:", e)


def generate_report_card():
    ranked_students = Student.objects.annotate(
        total_marks=Sum('studentmarks__marks')
    ).order_by('-total_marks', '-student_age')

    rank = 1
    for student in ranked_students:
        ReportCard.objects.create(
            student=student,
            student_rank=rank
        )
        rank += 1

    print("✅ Report cards generated successfully")
