# Quiz Exam System - Phase 1

A modern, responsive online quiz examination platform built with Django, Bootstrap, and HTML/CSS. This is Phase 1 of the system focusing on core functionality: user authentication, quiz management, and direct quiz attempts.

## Features

### Phase 1 Features
- ✅ **User Authentication**: Signup, Login, and Logout functionality
- ✅ **User Dashboard**: Overview of quiz statistics and available quizzes
- ✅ **Direct Quiz Attempt**: Users can directly attempt quizzes without course/lesson modules
- ✅ **Quiz Management**: Admin can create quizzes, questions, and multiple-choice options
- ✅ **Question Types**: Single-correct multiple-choice questions with radio button selection
- ✅ **Quiz Timer**: Countdown timer for each quiz with warning states
- ✅ **Automatic Submission**: Quiz auto-submits when time expires
- ✅ **Grading Logic**: Automatic score calculation with pass/fail determination
- ✅ **Result Display**: Detailed results showing score, percentage, and answer review
- ✅ **Attempt History**: Track all quiz attempts with dates and scores
- ✅ **Responsive UI**: Mobile-friendly design using Bootstrap 5
- ✅ **Modern Design**: Clean, professional interface with smooth transitions
- ✅ **Database Storage**: All attempts and answers stored persistently

## Tech Stack

- **Backend**: Django 5.2.6
- **Frontend**: HTML5, CSS3, JavaScript
- **CSS Framework**: Bootstrap 5.3.0
- **Icons**: Font Awesome 6.4.0
- **Database**: SQLite (default, can be changed)

## Project Structure

```
quiz_system/
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3
├── quiz_system/              # Project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── accounts/                 # User authentication app
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── quiz/                     # Quiz management app
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── templates/
│   ├── base.html
│   ├── accounts/
│   │   ├── login.html
│   │   └── signup.html
│   └── quiz/
│       ├── dashboard.html
│       ├── quiz_list.html
│       ├── quiz_attempt.html
│       ├── quiz_result.html
│       └── attempt_history.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Models

### Quiz Model
- `title`: Quiz title (unique)
- `description`: Quiz description
- `duration_minutes`: Time limit for quiz
- `total_marks`: Total marks for the quiz
- `passing_marks`: Marks required to pass
- `created_by`: Admin/creator (ForeignKey to User)
- `is_active`: Toggle quiz availability

### Question Model
- `quiz`: Associated quiz (ForeignKey)
- `question_text`: Question content
- `marks`: Marks for correct answer
- `order`: Display order

### Choice Model
- `question`: Associated question (ForeignKey)
- `choice_text`: Option text
- `is_correct`: Mark correct answer
- `order`: Display order

### Attempt Model
- `user`: Quiz taker (ForeignKey to User)
- `quiz`: Quiz attempted (ForeignKey)
- `started_at`: Attempt start time
- `completed_at`: Attempt completion time
- `total_marks_obtained`: Score obtained
- `total_marks`: Total quiz marks
- `is_passed`: Pass/fail status

### AttemptAnswer Model
- `attempt`: Associated attempt (ForeignKey)
- `question`: Associated question (ForeignKey)
- `selected_choice`: User's selected choice (ForeignKey)
- `is_correct`: Correctness flag
- `marks_obtained`: Marks for this answer

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone/Setup Project
```bash
cd path/to/quiz_system
```

### Step 2: Create Virtual Environment (if not already created)
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# or
source venv/bin/activate      # Linux/Mac
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```

### Step 6: Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage

### As an Admin/Quiz Creator
1. Go to `http://127.0.0.1:8000/admin/`
2. Login with superuser credentials
3. Navigate to "Quiz Management"
4. Create a new Quiz:
   - Fill in title, description, duration, total marks, passing marks
   - Click Save
5. Add Questions to the Quiz:
   - Click on the quiz to edit
   - Add questions with their marks and order
   - Click Save
6. Add Choices for each Question:
   - Edit each question
   - Add 2-4 choices per question
   - Mark one choice as correct
   - Arrange choices in order
   - Click Save

### As a User
1. Go to `http://127.0.0.1:8000/`
2. Click "Sign Up" to create an account
   - Enter username, name, email, and password
   - Click "Create Account"
3. Login with your credentials
4. From Dashboard:
   - View all available quizzes
   - Click "Start Quiz" on any quiz card
5. During Quiz Attempt:
   - Read each question carefully
   - Select one answer per question using radio buttons
   - Monitor the countdown timer
   - Click "Submit Quiz" to complete
6. View Results:
   - See your score and percentage
   - Review all answers with corrections
   - Check pass/fail status
7. View Attempt History:
   - Click "History" in navigation
   - See all previous attempts
   - Click "View Details" to review any attempt
   - Click "Re-attempt" to take the quiz again

## URL Routes

### Authentication URLs
- `/accounts/signup/` - User registration
- `/accounts/login/` - User login
- `/accounts/logout/` - User logout

### Quiz URLs
- `/quiz/` - User dashboard
- `/quiz/quizzes/` - Quiz list
- `/quiz/start/<quiz_id>/` - Start quiz attempt
- `/quiz/submit/<quiz_id>/` - Submit quiz answers
- `/quiz/result/<attempt_id>/` - View quiz results
- `/quiz/history/` - View attempt history

## Key Features Explained

### Quiz Timer
- Displays remaining time in MM:SS format
- Changes color when time is running low (yellow at 5 min, red at 1 min)
- Auto-submits quiz when time expires
- Prevents closing browser tab during active quiz

### Grading Logic
- Each question can have different marks
- Only fully correct answers get marks
- Partial credit not supported in Phase 1
- Pass/fail determined by passing_marks threshold
- Score calculated immediately after submission

### Responsive Design
- Desktop: Full feature layout with sidebar quiz info
- Tablet: Optimized column layout
- Mobile: Single-column layout, collapsed navigation
- All interactive elements touch-friendly

### Answer Review
- Shows all questions with user's answers
- Highlights correct answers in green
- Highlights incorrect answers in red
- Shows marks obtained per question
- Allows viewing corrections immediately

## Admin Features

### Quiz Admin
- Create and manage quizzes
- Set difficulty through marks and passing marks
- Inline question and choice creation
- Deactivate quizzes without deletion
- View attempt statistics

### Question Admin
- Bulk question management
- Set marks per question
- Control question order
- Inline choice creation

### Choice Admin
- Manage answer options
- Mark correct answer
- Order choices
- Search questions and quizzes

### Attempt Admin
- View all user attempts
- See scores and percentages
- Filter by quiz or pass/fail status
- Read-only access to prevent data tampering

### Answer Admin
- Review individual answers
- See correctness and marks
- Search by user or question
- Read-only access

## Customization

### Modify Quiz Settings
Edit `quiz_system/settings.py` to customize:
- `LOGIN_URL`: Change default login page
- `LOGIN_REDIRECT_URL`: Change post-login destination
- `LOGOUT_REDIRECT_URL`: Change post-logout destination

### Modify Styling
Edit `static/css/style.css` to change:
- Colors and gradients
- Typography and font sizes
- Spacing and layout
- Responsive breakpoints

### Modify JavaScript Behavior
Edit `static/js/script.js` to customize:
- Timer functionality
- Form validation
- Auto-close alerts duration
- Confirmation messages

## Database

The system uses SQLite by default. To use a different database (PostgreSQL, MySQL):

1. Install database adapter: `pip install psycopg2` (PostgreSQL)
2. Update `DATABASES` in `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'quiz_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```
3. Run migrations: `python manage.py migrate`

## Security Considerations

- CSRF protection enabled for all forms
- Password validation with Django's built-in validators
- User authentication required for all quiz views
- Admin panel access restricted to staff only
- SQL injection prevention through Django ORM
- XSS protection in templates

## Performance Optimization

- Prefetch related objects to reduce database queries
- Quiz timer runs client-side to reduce server load
- Static files compression recommended for production
- Database indexing on frequently searched fields

## Troubleshooting

### Issue: "No module named 'django'"
**Solution**: Activate virtual environment and run `pip install -r requirements.txt`

### Issue: Database migration errors
**Solution**: Run `python manage.py makemigrations` and `python manage.py migrate`

### Issue: Static files not loading
**Solution**: Run `python manage.py collectstatic --noinput` and ensure `DEBUG = True`

### Issue: Admin panel not accessible
**Solution**: Create superuser with `python manage.py createsuperuser`

## Future Enhancements (Phase 2+)

- Question categorization and topics
- Randomized question order
- Partial credit grading
- Question images and rich text
- Quiz scheduling and time slots
- Leaderboards and analytics
- Question banks and random selection
- Certificate generation
- Email notifications
- API endpoints for mobile app
- Advanced analytics and reporting

## License

This project is created for educational purposes.

## Support

For issues, questions, or feature requests, please contact the development team.

---

**Version**: 1.0.0 (Phase 1)  
**Last Updated**: December 2025  
**Status**: Production Ready
