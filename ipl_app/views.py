from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Match, Delivery
from django.db.models import Count, Sum

#  Matches per year
@api_view(['GET'])
def matches_per_year(request):
    data = Match.objects.values('season').annotate(matches=Count('id')).order_by('season')
    return Response(data)

# Matches won by teams
@api_view(['GET'])
def matches_won_by_team(request):
    data = Match.objects.values('season', 'winner').annotate(wins=Count('winner')).order_by('season')
    return Response(data)

#  Extra runs per team for a given year
@api_view(['GET'])
def extra_runs_per_team(request, year):
    matches = Match.objects.filter(season=year)
    data = Delivery.objects.filter(match__in=matches).values('bowling_team').annotate(extra_runs=Sum('extra_runs'))
    return Response(data)

#  Top economical bowlers for a given year
@api_view(['GET'])
def economical_bowlers(request, year):
    matches = Match.objects.filter(season=year)
    data = (
        Delivery.objects.filter(match__in=matches)
        .values('bowler')
        .annotate(total_runs=Sum('total_runs'), balls=Count('ball'))
        .annotate(economy=Sum('total_runs')*6.0/Count('ball'))
        .order_by('economy')[:10]
    )
    return Response(data)

#  Matches played vs won per team for a given year
@api_view(['GET'])
def matches_played_vs_won(request, year):
    matches = Match.objects.filter(season=year)
    played = {}
    won = {}
    for m in matches:
        played[m.team1] = played.get(m.team1, 0) + 1
        played[m.team2] = played.get(m.team2, 0) + 1
        if m.winner:
            won[m.winner] = won.get(m.winner, 0) + 1
    data = []
    for team in played:
        data.append({
            'team': team,
            'matches_played': played[team],
            'matches_won': won.get(team, 0)
        })
    return Response(data)

from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to IPL Dashboard</h1><p>Use /api/ endpoints to fetch data.</p>")

