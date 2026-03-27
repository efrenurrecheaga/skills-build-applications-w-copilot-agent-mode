from django.core.management.base import BaseCommand
from django.conf import settings
from django.db import connections
from bson import ObjectId

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        db = connections['default'].cursor().db_conn
        # Eliminar datos previos
        db.users.delete_many({})
        db.teams.delete_many({})
        db.activities.delete_many({})
        db.leaderboard.delete_many({})
        db.workouts.delete_many({})

        # Equipos
        marvel_id = ObjectId()
        dc_id = ObjectId()
        teams = [
            {'_id': marvel_id, 'name': 'Marvel'},
            {'_id': dc_id, 'name': 'DC'}
        ]
        db.teams.insert_many(teams)

        # Usuarios
        users = [
            {'_id': ObjectId(), 'name': 'Spider-Man', 'email': 'spiderman@marvel.com', 'team_id': marvel_id},
            {'_id': ObjectId(), 'name': 'Iron Man', 'email': 'ironman@marvel.com', 'team_id': marvel_id},
            {'_id': ObjectId(), 'name': 'Batman', 'email': 'batman@dc.com', 'team_id': dc_id},
            {'_id': ObjectId(), 'name': 'Wonder Woman', 'email': 'wonderwoman@dc.com', 'team_id': dc_id},
        ]
        db.users.insert_many(users)

        # Actividades
        activities = [
            {'_id': ObjectId(), 'user_email': 'spiderman@marvel.com', 'activity': 'Running', 'duration': 30},
            {'_id': ObjectId(), 'user_email': 'ironman@marvel.com', 'activity': 'Cycling', 'duration': 45},
            {'_id': ObjectId(), 'user_email': 'batman@dc.com', 'activity': 'Swimming', 'duration': 25},
            {'_id': ObjectId(), 'user_email': 'wonderwoman@dc.com', 'activity': 'Yoga', 'duration': 40},
        ]
        db.activities.insert_many(activities)

        # Leaderboard
        leaderboard = [
            {'_id': ObjectId(), 'user_email': 'spiderman@marvel.com', 'points': 100},
            {'_id': ObjectId(), 'user_email': 'ironman@marvel.com', 'points': 90},
            {'_id': ObjectId(), 'user_email': 'batman@dc.com', 'points': 95},
            {'_id': ObjectId(), 'user_email': 'wonderwoman@dc.com', 'points': 110},
        ]
        db.leaderboard.insert_many(leaderboard)

        # Workouts
        workouts = [
            {'_id': ObjectId(), 'user_email': 'spiderman@marvel.com', 'workout': 'Push-ups', 'reps': 50},
            {'_id': ObjectId(), 'user_email': 'ironman@marvel.com', 'workout': 'Sit-ups', 'reps': 60},
            {'_id': ObjectId(), 'user_email': 'batman@dc.com', 'workout': 'Pull-ups', 'reps': 40},
            {'_id': ObjectId(), 'user_email': 'wonderwoman@dc.com', 'workout': 'Squats', 'reps': 70},
        ]
        db.workouts.insert_many(workouts)

        # Índice único en email
        db.users.create_index('email', unique=True)

        self.stdout.write(self.style.SUCCESS('octofit_db database populated with test data.'))
