from django.db import models

class Match(models.Model):
    season = models.IntegerField()
    city = models.CharField(max_length=100, null=True)
    date = models.DateField()
    team1 = models.CharField(max_length=100)
    team2 = models.CharField(max_length=100)
    toss_winner = models.CharField(max_length=100)
    toss_decision = models.CharField(max_length=50)
    result = models.CharField(max_length=50)
    winner = models.CharField(max_length=100, null=True, blank=True)
    win_by_runs = models.IntegerField()
    win_by_wickets = models.IntegerField()
    player_of_match = models.CharField(max_length=100, null=True, blank=True)
    venue = models.CharField(max_length=200)

class Delivery(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE)
    inning = models.IntegerField()
    batting_team = models.CharField(max_length=100)
    bowling_team = models.CharField(max_length=100)
    over = models.IntegerField()
    ball = models.IntegerField()
    bowler = models.CharField(max_length=100)
    batsman = models.CharField(max_length=100)
    total_runs = models.IntegerField()
    extra_runs = models.IntegerField()
