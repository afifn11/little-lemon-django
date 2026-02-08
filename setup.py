#!/usr/bin/env python3
"""
Setup script untuk Little Lemon Restaurant Project
Jalankan dengan: python setup.py
"""
import os
import sys
import subprocess


def run_command(command, description):
    """Run a command and print status"""
    print(f"\n{'='*70}")
    print(f"  {description}")
    print(f"{'='*70}")
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            check=True,
            capture_output=False,
            text=True
        )
        print(f"✓ {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} - FAILED")
        print(f"Error: {e}")
        return False


def main():
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║                                                                ║
    ║         LITTLE LEMON RESTAURANT - SETUP WIZARD                ║
    ║                                                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"✓ Python version: {sys.version}")
    
    # Step 1: Run migrations
    if not run_command(
        "python manage.py migrate",
        "Setting up database"
    ):
        print("\n⚠ Migration failed. Make sure Django is installed.")
        print("  Run: pip install django pillow")
        sys.exit(1)
    
    # Step 2: Populate menu
    if not run_command(
        "python manage.py populate_menu",
        "Adding sample menu items"
    ):
        print("\n⚠ Failed to populate menu")
    
    # Success message
    print(f"""
    {'='*70}
    
                        ✓ SETUP COMPLETE!
    
    {'='*70}
    
    Next steps:
    
    1. Start the server:
       python manage.py runserver
    
    2. Open your browser:
       http://127.0.0.1:8000/
    
    3. (Optional) Create admin user:
       python manage.py createsuperuser
    
    {'='*70}
    
    Available pages:
    
    ✓ Home:        http://127.0.0.1:8000/
    ✓ Menu:        http://127.0.0.1:8000/menu/
    ✓ About:       http://127.0.0.1:8000/about/
    ✓ Book:        http://127.0.0.1:8000/book/
    ✓ Admin:       http://127.0.0.1:8000/admin/
    
    {'='*70}
    
    Happy coding! 🍋
    
    """)


if __name__ == "__main__":
    main()
