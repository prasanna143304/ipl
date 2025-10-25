from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Root URL
    path('/matches-per-year/', views.matches_per_year),
    path('/matches-won/', views.matches_won_by_team),
    path('/extra-runs/<int:year>/', views.extra_runs_per_team),
    path('/economical-bowlers/<int:year>/', views.economical_bowlers),
    path('/matches-played-vs-won/<int:year>/', views.matches_played_vs_won),
]
