import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'camden_scouts.settings')
django.setup()

from scout_app.models import Learner, ParentProfile
from django.contrib.auth.models import User

print("Testing database setup...")

# Check if tables exist
try:
    learner_count = Learner.objects.count()
    print(f"✓ Learners table exists with {learner_count} records")
except Exception as e:
    print(f"✗ Learners table error: {e}")

try:
    parent_count = ParentProfile.objects.count() 
    print(f"✓ ParentProfile table exists with {parent_count} records")
except Exception as e:
    print(f"✗ ParentProfile table error: {e}")

print("Test complete!")