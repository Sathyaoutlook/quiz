from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from quiz.models import Quiz, Question, Choice


class Command(BaseCommand):
    help = 'Populate sample quiz data for testing'

    def handle(self, *args, **options):
        # Create a superuser if not exists
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@quizsystem.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True,
            }
        )

        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('✓ Admin user created: admin / admin123'))
        else:
            self.stdout.write(self.style.WARNING('✓ Admin user already exists'))

        # Create a test user
        test_user, created = User.objects.get_or_create(
            username='testuser',
            defaults={
                'email': 'test@quizsystem.com',
                'first_name': 'Test',
                'last_name': 'User',
            }
        )

        if created:
            test_user.set_password('test123')
            test_user.save()
            self.stdout.write(self.style.SUCCESS('✓ Test user created: testuser / test123'))
        else:
            self.stdout.write(self.style.WARNING('✓ Test user already exists'))

        # Create sample quizzes
        quiz1, created = Quiz.objects.get_or_create(
            title='Python Basics',
            defaults={
                'description': 'Test your knowledge of Python fundamentals including data types, loops, and functions.',
                'duration_minutes': 30,
                'total_marks': 100,
                'passing_marks': 50,
                'created_by': admin_user,
                'is_active': True,
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS('✓ Quiz 1 created: Python Basics'))
            
            # Add questions to Quiz 1
            q1 = Question.objects.create(
                quiz=quiz1,
                question_text='What is the output of print(2 ** 3)?',
                marks=10,
                order=1
            )
            Choice.objects.create(question=q1, choice_text='6', is_correct=False, order=1)
            Choice.objects.create(question=q1, choice_text='8', is_correct=True, order=2)
            Choice.objects.create(question=q1, choice_text='9', is_correct=False, order=3)
            Choice.objects.create(question=q1, choice_text='2', is_correct=False, order=4)

            q2 = Question.objects.create(
                quiz=quiz1,
                question_text='Which of the following is a mutable data type in Python?',
                marks=10,
                order=2
            )
            Choice.objects.create(question=q2, choice_text='Tuple', is_correct=False, order=1)
            Choice.objects.create(question=q2, choice_text='String', is_correct=False, order=2)
            Choice.objects.create(question=q2, choice_text='List', is_correct=True, order=3)
            Choice.objects.create(question=q2, choice_text='Integer', is_correct=False, order=4)

            q3 = Question.objects.create(
                quiz=quiz1,
                question_text='What keyword is used to create a function in Python?',
                marks=10,
                order=3
            )
            Choice.objects.create(question=q3, choice_text='function', is_correct=False, order=1)
            Choice.objects.create(question=q3, choice_text='def', is_correct=True, order=2)
            Choice.objects.create(question=q3, choice_text='declare', is_correct=False, order=3)
            Choice.objects.create(question=q3, choice_text='define', is_correct=False, order=4)

            q4 = Question.objects.create(
                quiz=quiz1,
                question_text='Which of the following creates a list in Python?',
                marks=10,
                order=4
            )
            Choice.objects.create(question=q4, choice_text='{}', is_correct=False, order=1)
            Choice.objects.create(question=q4, choice_text='()', is_correct=False, order=2)
            Choice.objects.create(question=q4, choice_text='[]', is_correct=True, order=3)
            Choice.objects.create(question=q4, choice_text='<>', is_correct=False, order=4)

            q5 = Question.objects.create(
                quiz=quiz1,
                question_text='What is the correct way to import a module?',
                marks=10,
                order=5
            )
            Choice.objects.create(question=q5, choice_text='include math', is_correct=False, order=1)
            Choice.objects.create(question=q5, choice_text='import math', is_correct=True, order=2)
            Choice.objects.create(question=q5, choice_text='from math', is_correct=False, order=3)
            Choice.objects.create(question=q5, choice_text='use math', is_correct=False, order=4)

        else:
            self.stdout.write(self.style.WARNING('✓ Quiz 1 already exists'))

        # Create second sample quiz
        quiz2, created = Quiz.objects.get_or_create(
            title='Django Web Development',
            defaults={
                'description': 'Master Django framework concepts including models, views, templates, and URL routing.',
                'duration_minutes': 45,
                'total_marks': 150,
                'passing_marks': 75,
                'created_by': admin_user,
                'is_active': True,
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS('✓ Quiz 2 created: Django Web Development'))
            
            # Add questions to Quiz 2
            q1 = Question.objects.create(
                quiz=quiz2,
                question_text='What is Django ORM used for?',
                marks=15,
                order=1
            )
            Choice.objects.create(question=q1, choice_text='Database object mapping', is_correct=True, order=1)
            Choice.objects.create(question=q1, choice_text='Template rendering', is_correct=False, order=2)
            Choice.objects.create(question=q1, choice_text='URL routing', is_correct=False, order=3)
            Choice.objects.create(question=q1, choice_text='Authentication', is_correct=False, order=4)

            q2 = Question.objects.create(
                quiz=quiz2,
                question_text='Which Django component handles database interactions?',
                marks=15,
                order=2
            )
            Choice.objects.create(question=q2, choice_text='Views', is_correct=False, order=1)
            Choice.objects.create(question=q2, choice_text='Models', is_correct=True, order=2)
            Choice.objects.create(question=q2, choice_text='Templates', is_correct=False, order=3)
            Choice.objects.create(question=q2, choice_text='Forms', is_correct=False, order=4)

            q3 = Question.objects.create(
                quiz=quiz2,
                question_text='What file contains URL patterns in Django?',
                marks=15,
                order=3
            )
            Choice.objects.create(question=q3, choice_text='views.py', is_correct=False, order=1)
            Choice.objects.create(question=q3, choice_text='settings.py', is_correct=False, order=2)
            Choice.objects.create(question=q3, choice_text='urls.py', is_correct=True, order=3)
            Choice.objects.create(question=q3, choice_text='models.py', is_correct=False, order=4)

            q4 = Question.objects.create(
                quiz=quiz2,
                question_text='What Django command creates a new app?',
                marks=15,
                order=4
            )
            Choice.objects.create(question=q4, choice_text='django-admin create', is_correct=False, order=1)
            Choice.objects.create(question=q4, choice_text='manage.py startapp', is_correct=True, order=2)
            Choice.objects.create(question=q4, choice_text='python django start', is_correct=False, order=3)
            Choice.objects.create(question=q4, choice_text='django new app', is_correct=False, order=4)

            q5 = Question.objects.create(
                quiz=quiz2,
                question_text='Which file contains app settings in Django?',
                marks=15,
                order=5
            )
            Choice.objects.create(question=q5, choice_text='config.py', is_correct=False, order=1)
            Choice.objects.create(question=q5, choice_text='settings.py', is_correct=True, order=2)
            Choice.objects.create(question=q5, choice_text='apps.py', is_correct=False, order=3)
            Choice.objects.create(question=q5, choice_text='setup.py', is_correct=False, order=4)

        else:
            self.stdout.write(self.style.WARNING('✓ Quiz 2 already exists'))

        self.stdout.write(self.style.SUCCESS('\n✓ Sample data population complete!'))
        self.stdout.write(self.style.SUCCESS('\nYou can now login at: http://127.0.0.1:8000/accounts/login/'))
        self.stdout.write(self.style.SUCCESS('Admin credentials: admin / admin123'))
        self.stdout.write(self.style.SUCCESS('Test user credentials: testuser / test123'))
