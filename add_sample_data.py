import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.core.files import File
from books.models import Book

User = get_user_model()

BASE = os.path.dirname(os.path.abspath(__file__))
IMAGES_FOLDER = os.path.join(BASE, 'media', 'books')

print(f"Looking for images in: {IMAGES_FOLDER}")
if not os.path.exists(IMAGES_FOLDER):
    print("ERROR: media/books folder not found!")
    print("Please unzip book_covers.zip into media/books/ first.")
    exit()

image_files = os.listdir(IMAGES_FOLDER)
print(f"Found {len(image_files)} images\n")

print("Creating users...")
users_data = [
    {'username': 'rahul_kct',     'password': 'pass1234', 'email': 'rahul@kct.ac.in',   'first_name': 'Rahul',  'last_name': 'Kumar',  'college': 'Kumaraguru College of Technology'},
    {'username': 'priya_student', 'password': 'pass1234', 'email': 'priya@psg.edu',      'first_name': 'Priya',  'last_name': 'Sharma', 'college': 'PSG College of Technology'},
    {'username': 'arjun_cbe',     'password': 'pass1234', 'email': 'arjun@cit.edu',      'first_name': 'Arjun',  'last_name': 'Raj',    'college': 'Coimbatore Institute of Technology'},
    {'username': 'sneha_books',   'password': 'pass1234', 'email': 'sneha@amrita.edu',   'first_name': 'Sneha',  'last_name': 'Menon',  'college': 'Amrita University'},
]
users = []
for u in users_data:
    obj, created = User.objects.get_or_create(username=u['username'], defaults={
        'email': u['email'], 'first_name': u['first_name'],
        'last_name': u['last_name'], 'college': u['college'],
    })
    if created:
        obj.set_password(u['password'])
        obj.save()
        print(f"  Created: {obj.username}")
    else:
        print(f"  Exists:  {obj.username}")
    users.append(obj)

print("\nCreating books...")
books_data = [
    {'title': 'Engineering Mathematics Vol 1',      'author': 'Dr. B.S. Grewal',                'category': 'engineering', 'subject': 'Mathematics',               'edition': '44th Edition',  'condition': 'good', 'price': 350, 'original_price': 650,  'seller': users[0], 'img': 'grewal_math.jpg',       'description': 'Comprehensive engineering mathematics. Covers calculus, differential equations, linear algebra. Minor pencil marks on a few pages.'},
    {'title': 'Data Structures and Algorithms',     'author': 'Michael T. Goodrich',             'category': 'engineering', 'subject': 'Computer Science',          'edition': '1st Edition',   'condition': 'new',  'price': 480, 'original_price': 900,  'seller': users[1], 'img': 'goodrich_python.jpg',   'description': 'Barely used. No marks, no highlights. Perfect condition.'},
    {'title': "Gray's Anatomy for Students",        'author': 'Richard Drake',                   'category': 'medical',     'subject': 'Anatomy',                   'edition': '3rd Edition',   'condition': 'good', 'price': 800, 'original_price': 1800, 'seller': users[2], 'img': 'grays_anatomy.jpg',    'description': 'Some highlighting in chapters 3-5. All diagrams intact. Essential for first year MBBS.'},
    {'title': 'Organic Chemistry',                  'author': 'Morrison and Boyd',               'category': 'science',     'subject': 'Chemistry',                 'edition': '7th Edition',   'condition': 'fair', 'price': 200, 'original_price': 550,  'seller': users[3], 'img': 'morrison_boyd.jpg',    'description': 'Used but all content readable. Great for JEE and degree chemistry.'},
    {'title': 'Principles of Management',           'author': 'P.C. Tripathi',                   'category': 'management',  'subject': 'Management',                'edition': '6th Edition',   'condition': 'good', 'price': 180, 'original_price': 380,  'seller': users[0], 'img': 'tripathi_mgmt.jpg',    'description': 'Clean copy with light notes in margins. Good for MBA first year.'},
    {'title': 'Signals and Systems',                'author': 'Alan V. Oppenheim',               'category': 'engineering', 'subject': 'Electronics & Communication','edition': '2nd Edition',  'condition': 'good', 'price': 320, 'original_price': 699,  'seller': users[1], 'img': 'oppenheim_signals.jpg', 'description': 'Used for 2 semesters. Some pencil marks but mostly clean. Essential for ECE.'},
    {'title': 'Financial Accounting',               'author': 'R.L. Gupta & V.K. Gupta',         'category': 'commerce',    'subject': 'Accounting',                'edition': '19th Edition',  'condition': 'new',  'price': 250, 'original_price': 420,  'seller': users[2], 'img': 'financial_acc.jpg',    'description': 'Brand new, never used. Bought two copies by mistake.'},
    {'title': 'Introduction to Algorithms (CLRS)',  'author': 'Cormen, Leiserson, Rivest, Stein', 'category': 'engineering', 'subject': 'Computer Science',          'edition': '3rd Edition',   'condition': 'good', 'price': 600, 'original_price': 1200, 'seller': users[3], 'img': 'clrs.jpg',              'description': 'The bible of algorithms. Light highlighting on sorting chapters. Must have for CS.'},
    {'title': 'Human Anatomy & Physiology',         'author': 'Elaine N. Marieb',                'category': 'medical',     'subject': 'Physiology',                'edition': '9th Edition',   'condition': 'fair', 'price': 500, 'original_price': 1400, 'seller': users[0], 'img': 'marieb_anatomy.jpg',   'description': 'All chapters intact with detailed color diagrams. Some underlining throughout.'},
    {'title': 'Business Law',                       'author': 'N.D. Kapoor',                     'category': 'law',         'subject': 'Business Law',              'edition': '33rd Edition',  'condition': 'good', 'price': 220, 'original_price': 450,  'seller': users[1], 'img': 'kapoor_law.jpg',        'description': 'Covers contract law, company law, and more. Useful for commerce and law students.'},
    {'title': 'Computer Networks',                  'author': 'Andrew S. Tanenbaum',             'category': 'engineering', 'subject': 'Computer Networks',         'edition': '5th Edition',   'condition': 'good', 'price': 400, 'original_price': 799,  'seller': users[2], 'img': 'tanenbaum_net.jpg',    'description': 'Covers OSI model, TCP/IP, wireless networks. Minimal writing inside.'},
    {'title': 'Pharmacology for Medical Graduates', 'author': 'K.D. Tripathi',                   'category': 'medical',     'subject': 'Pharmacology',              'edition': '8th Edition',   'condition': 'new',  'price': 650, 'original_price': 1100, 'seller': users[3], 'img': 'tripathi_pharma.jpg',  'description': 'Like new. Used only for one exam. Comprehensive coverage of all drug classes.'},
]

for b in books_data:
    img_filename = b.pop('img')
    book, created = Book.objects.get_or_create(
        title=b['title'], seller=b['seller'],
        defaults={k: v for k, v in b.items() if k != 'seller'},
    )
    if created:
        img_path = os.path.join(IMAGES_FOLDER, img_filename)
        if os.path.exists(img_path):
            with open(img_path, 'rb') as f:
                book.image.save(img_filename, File(f), save=True)
            print(f"  Added + image: {book.title} — Rs.{book.price}")
        else:
            print(f"  Added NO image: {book.title} (missing: {img_filename})")
    else:
        print(f"  Already exists: {book.title}")

print(f"\n{'='*55}")
print(f"  {Book.objects.count()} books  |  {User.objects.count()} users in database")
print(f"{'='*55}")
print(f"\nPasswords for all accounts: pass1234")
print(f"Users: rahul_kct | priya_student | arjun_cbe | sneha_books")
print(f"\npython manage.py runserver  →  http://127.0.0.1:8000")
