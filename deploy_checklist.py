#!/usr/bin/env python
"""
Deployment Checklist for Camden Scouts
Run this script to verify your deployment settings
"""

import os
import sys
import django
from pathlib import Path

def check_deployment_settings():
    """Check all critical deployment settings"""
    
    # Add project root to Python path
    project_root = Path(__file__).resolve().parent
    sys.path.append(str(project_root))
    
    # Set Django settings module
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'camden_scouts.settings')
    
    try:
        django.setup()
    except django.core.exceptions.ImproperlyConfigured as e:
        print(f"❌ Django setup failed: {e}")
        return False
    
    from django.conf import settings
    from django.core.checks import run_checks
    
    print("🚀 Camden Scouts Deployment Checklist")
    print("=" * 50)
    
    # Check critical settings
    checks_passed = True
    
    # 1. Debug mode
    print(f"✓ DEBUG mode: {settings.DEBUG}")
    if settings.DEBUG:
        print("   ⚠️  WARNING: DEBUG should be False in production!")
        checks_passed = False
    
    # 2. Allowed hosts
    print(f"✓ ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}")
    if not settings.ALLOWED_HOSTS:
        print("   ❌ ERROR: ALLOWED_HOSTS must be configured!")
        checks_passed = False
    elif 'yourusername.pythonanywhere.com' in settings.ALLOWED_HOSTS:
        print("   ⚠️  Remember to replace 'yourusername' with your actual PythonAnywhere username")
    
    # 3. Database
    print(f"✓ Database Engine: {settings.DATABASES['default']['ENGINE']}")
    db_engine = settings.DATABASES['default']['ENGINE']
    if 'sqlite3' in db_engine:
        print("   ℹ️  Using SQLite (fine for free tier)")
    elif 'mysql' in db_engine:
        print("   ℹ️  Using MySQL (good for production)")
    
    # 4. Static files
    print(f"✓ STATIC_ROOT: {settings.STATIC_ROOT}")
    if not settings.STATIC_ROOT:
        print("   ❌ ERROR: STATIC_ROOT must be set for production!")
        checks_passed = False
    
    # 5. Media files
    print(f"✓ MEDIA_ROOT: {settings.MEDIA_ROOT}")
    
    # 6. Secret key
    secret_key = settings.SECRET_KEY
    if 'django-insecure' in secret_key or len(secret_key) < 20:
        print("   ⚠️  WARNING: Consider using a stronger SECRET_KEY in production")
    
    # 7. Installed apps
    required_apps = ['whitenoise.runserver_nostatic'] if not settings.DEBUG else []
    for app in required_apps:
        if app not in settings.INSTALLED_APPS:
            print(f"   ⚠️  Consider adding '{app}' for production")
    
    # 8. Middleware
    required_middleware = ['whitenoise.middleware.WhiteNoiseMiddleware']
    for middleware in required_middleware:
        if middleware not in settings.MIDDLEWARE:
            print(f"   ⚠️  Consider adding '{middleware}' for static files")
    
    # 9. Run Django system checks
    print("\n🔍 Running Django system checks...")
    system_checks = run_checks()
    if system_checks:
        print("   ❌ System check errors found:")
        for check in system_checks:
            print(f"      - {check}")
        checks_passed = False
    else:
        print("   ✓ All system checks passed")
    
    # 10. Check directories
    print("\n📁 Directory checks:")
    directories_to_check = [
        (settings.STATIC_ROOT, "STATIC_ROOT"),
        (settings.MEDIA_ROOT, "MEDIA_ROOT"),
        (project_root, "Project Root"),
    ]
    
    for dir_path, dir_name in directories_to_check:
        if dir_path and os.path.exists(dir_path):
            print(f"   ✓ {dir_name}: {dir_path} (exists)")
        elif dir_path:
            print(f"   ⚠️  {dir_name}: {dir_path} (does not exist, will be created)")
        else:
            print(f"   ❌ {dir_name}: Not set")
    
    print("\n" + "=" * 50)
    if checks_passed:
        print("✅ Deployment checklist PASSED - Ready for PythonAnywhere!")
        return True
    else:
        print("❌ Deployment checklist FAILED - Please fix issues above")
        return False

def check_pythonanywhere_specific():
    """Check PythonAnywhere specific requirements"""
    print("\n🐍 PythonAnywhere Specific Checks")
    print("=" * 30)
    
    # Check if we're on PythonAnywhere
    is_pythonanywhere = 'PYTHONANYWHERE_DOMAIN' in os.environ
    
    if is_pythonanywhere:
        print("✓ Running on PythonAnywhere")
        
        # Check virtual environment
        virtual_env = os.environ.get('VIRTUAL_ENV', '')
        if virtual_env:
            print(f"✓ Virtual environment: {virtual_env}")
        else:
            print("⚠️  No virtual environment detected")
            
        # Check Python version
        python_version = sys.version
        print(f"✓ Python version: {python_version.split()[0]}")
        
    else:
        print("ℹ️  Not running on PythonAnywhere (local development)")
    
    return True

if __name__ == "__main__":
    # Run both checks
    settings_ok = check_deployment_settings()
    pythonanywhere_ok = check_pythonanywhere_specific()
    
    if settings_ok and pythonanywhere_ok:
        print("\n🎉 All checks completed successfully!")
        print("\nNext steps:")
        print("1. Update ALLOWED_HOSTS with your PythonAnywhere username")
        print("2. Run: python manage.py collectstatic")
        print("3. Run: python manage.py migrate")
        print("4. Deploy to PythonAnywhere!")
    else:
        print("\n💥 Some checks failed. Please fix the issues above.")
        sys.exit(1)