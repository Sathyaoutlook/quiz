from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.http import JsonResponse
from datetime import timedelta
from .models import Quiz, Attempt, AttemptAnswer, Question, Choice


@login_required(login_url='accounts:login')
def dashboard(request):
    """User dashboard showing quiz statistics and available quizzes"""
    user_attempts = request.user.quiz_attempts.all()
    total_attempts = user_attempts.count()
    passed_attempts = user_attempts.filter(is_passed=True).count()
    
    quizzes = Quiz.objects.filter(is_active=True)
    attempted_quizzes = user_attempts.values_list('quiz_id', flat=True)
    
    context = {
        'total_attempts': total_attempts,
        'passed_attempts': passed_attempts,
        'quizzes': quizzes,
        'attempted_quizzes': list(attempted_quizzes),
    }
    return render(request, 'quiz/dashboard.html', context)


@login_required(login_url='accounts:login')
def quiz_list(request):
    """List all available quizzes"""
    quizzes = Quiz.objects.filter(is_active=True)
    user_attempts = request.user.quiz_attempts.all()
    attempted_quizzes = {attempt.quiz_id: attempt for attempt in user_attempts}
    
    context = {
        'quizzes': quizzes,
        'attempted_quizzes': attempted_quizzes,
    }
    return render(request, 'quiz/quiz_list.html', context)


@login_required(login_url='accounts:login')
def start_quiz(request, quiz_id):
    """Start a quiz attempt"""
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    
    # Check if user already has an attempt for this quiz
    existing_attempt = Attempt.objects.filter(user=request.user, quiz=quiz).first()
    if existing_attempt and existing_attempt.completed_at:
        messages.info(request, "You have already completed this quiz.")
        return redirect('quiz:quiz_result', attempt_id=existing_attempt.id)
    
    if existing_attempt:
        attempt = existing_attempt
    else:
        attempt = Attempt.objects.create(
            user=request.user,
            quiz=quiz,
            total_marks=quiz.total_marks
        )
    
    questions = quiz.questions.all().prefetch_related('choices')
    
    context = {
        'quiz': quiz,
        'attempt': attempt,
        'questions': questions,
        'duration_minutes': quiz.duration_minutes,
    }
    return render(request, 'quiz/quiz_attempt.html', context)


@login_required(login_url='accounts:login')
def submit_quiz(request, quiz_id):
    """Submit quiz answers and calculate score"""
    if request.method != 'POST':
        return redirect('quiz:quiz_list')
    
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    attempt = get_object_or_404(Attempt, user=request.user, quiz=quiz)
    
    if attempt.completed_at:
        return redirect('quiz:quiz_result', attempt_id=attempt.id)
    
    total_marks = 0
    questions = quiz.questions.all()
    
    for question in questions:
        choice_id = request.POST.get(f'question_{question.id}')
        
        if choice_id:
            try:
                selected_choice = Choice.objects.get(id=choice_id, question=question)
                is_correct = selected_choice.is_correct
            except Choice.DoesNotExist:
                is_correct = False
                selected_choice = None
        else:
            selected_choice = None
            is_correct = False
        
        marks_obtained = question.marks if is_correct else 0
        total_marks += marks_obtained
        
        AttemptAnswer.objects.create(
            attempt=attempt,
            question=question,
            selected_choice=selected_choice,
            is_correct=is_correct,
            marks_obtained=marks_obtained
        )
    
    # Update attempt with results
    attempt.total_marks_obtained = total_marks
    attempt.is_passed = total_marks >= quiz.passing_marks
    attempt.completed_at = timezone.now()
    attempt.save()
    
    messages.success(request, 'Quiz submitted successfully!')
    return redirect('quiz:quiz_result', attempt_id=attempt.id)


@login_required(login_url='accounts:login')
def quiz_result(request, attempt_id):
    """Display quiz result with detailed breakdown"""
    attempt = get_object_or_404(Attempt, id=attempt_id, user=request.user)
    
    if not attempt.completed_at:
        messages.warning(request, "Quiz not completed yet.")
        return redirect('quiz:start_quiz', quiz_id=attempt.quiz.id)
    
    answers = attempt.answers.all().select_related('question', 'selected_choice')
    percentage = (attempt.total_marks_obtained / attempt.total_marks * 100) if attempt.total_marks > 0 else 0
    
    context = {
        'attempt': attempt,
        'answers': answers,
        'percentage': round(percentage, 2),
        'quiz': attempt.quiz,
    }
    return render(request, 'quiz/quiz_result.html', context)


@login_required(login_url='accounts:login')
def attempt_history(request):
    """Display user's quiz attempt history"""
    attempts = request.user.quiz_attempts.filter(completed_at__isnull=False).order_by('-completed_at')
    
    context = {
        'attempts': attempts,
    }
    return render(request, 'quiz/attempt_history.html', context)

