# import csv
# import os
# import django

# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
# django.setup()

# from ipl_app.models import Match, Delivery

# # Load matches.csv
# with open('matches.csv', newline='', encoding='utf-8') as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         Match.objects.create(
#             season=int(row['season']),
#             city=row['city'] or None,
#             date=row['date'],
#             team1=row['team1'],
#             team2=row['team2'],
#             toss_winner=row['toss_winner'],
#             toss_decision=row['toss_decision'],
#             result=row['result'],
#             winner=row['winner'] or None,
#             win_by_runs=int(row['win_by_runs']),
#             win_by_wickets=int(row['win_by_wickets']),
#             player_of_match=row['player_of_match'] or None,
#             venue=row['venue']
#         )

# # Load deliveries.csv
# with open('deliveries.csv', newline='', encoding='utf-8') as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         Delivery.objects.create(
#             match_id=int(row['match_id']),
#             inning=int(row['inning']),
#             batting_team=row['batting_team'],
#             bowling_team=row['bowling_team'],
#             over=int(row['over']),
#             ball=int(row['ball']),
#             bowler=row['bowler'],
#             batsman=row['batsman'],
#             total_runs=int(row['total_runs']),
#             extra_runs=int(row['extra_runs'])
#         )

# print("Data loaded successfully!")
