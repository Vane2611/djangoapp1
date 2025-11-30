from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from .models import Course, Trainer, Announcement
from django.urls import reverse_lazy

# Create your views here.


class CourseListView(ListView):
    model = Course

class CourseDetailView(DetailView):
    model = Course

class CourseCreateView(CreateView):
    model = Course
    fields = ['title', 'description', 'duration']
    success_url = reverse_lazy('course-list')

class TrainerListView(ListView):
    model = Trainer

class TrainerDetailView(DetailView):
    model = Trainer

class TrainerCreateView(CreateView):
    model = Trainer
    fields = ['name', 'bio', 'experience_years']
    success_url = reverse_lazy('trainer-list')

class AnnouncementListView(ListView):
    model = Announcement

class AnnouncementDetailView(DetailView):
    model = Announcement

class AnnouncementCreateView(CreateView):
    model = Announcement
    fields = ['title', 'message']
    success_url = reverse_lazy('announcement-list')

