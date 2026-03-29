import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookdisplay_project.settings')
django.setup()

from books.models import Book

# Clear existing books
print("Clearing existing books...")
Book.objects.all().delete()

# Create a list of 20 books across different categories
books_data = [
    # Fiction
    {
        'name': 'To Kill a Mockingbird',
        'category': 'Fiction',
        'description': 'A classic novel about racial injustice and childhood innocence in the American South during the 1930s. Harper Lee\'s masterpiece explores themes of morality and human nature.',
        'rating': 4.8
    },
    {
        'name': 'The Great Gatsby',
        'category': 'Fiction',
        'description': 'F. Scott Fitzgerald\'s tale of wealth, love, and the American Dream in the Jazz Age. A story of decadence and tragedy set in the Roaring Twenties.',
        'rating': 4.4
    },
    {
        'name': '1984',
        'category': 'Fiction',
        'description': 'George Orwell\'s dystopian masterpiece about totalitarianism, surveillance, and the dangers of authoritarianism in a future world.',
        'rating': 4.7
    },
    {
        'name': 'Pride and Prejudice',
        'category': 'Fiction',
        'description': 'Jane Austen\'s beloved novel of manners, romance, and social class in early 19th century England. A timeless story of Elizabeth Bennet and Mr. Darcy.',
        'rating': 4.6
    },
    
    # Science Fiction
    {
        'name': 'Dune',
        'category': 'Science Fiction',
        'description': 'Frank Herbert\'s epic tale of politics, religion, and ecology on the desert planet Arrakis. A sweeping saga of power and prophecy.',
        'rating': 4.6
    },
    {
        'name': 'Foundation',
        'category': 'Science Fiction',
        'description': 'Isaac Asimov\'s groundbreaking saga about the fall and rise of galactic civilizations, featuring the science of psychohistory.',
        'rating': 4.5
    },
    {
        'name': 'The Martian',
        'category': 'Science Fiction',
        'description': 'Andy Weir\'s thrilling story of survival on Mars. An astronaut must use science and ingenuity to survive after being stranded alone on the red planet.',
        'rating': 4.7
    },
    {
        'name': 'Neuromancer',
        'category': 'Science Fiction',
        'description': 'William Gibson\'s cyberpunk classic that defined a genre. A hacker is hired for one last job in cyberspace in this groundbreaking novel.',
        'rating': 4.2
    },
    
    # Mystery & Thriller
    {
        'name': 'The Girl with the Dragon Tattoo',
        'category': 'Mystery',
        'description': 'Stieg Larsson\'s gripping thriller featuring journalist Mikael Blomkvist and hacker Lisbeth Salander investigating a decades-old disappearance.',
        'rating': 4.3
    },
    {
        'name': 'Gone Girl',
        'category': 'Mystery',
        'description': 'Gillian Flynn\'s psychological thriller about a marriage gone terribly wrong. What really happened to Amy Dunne on her fifth wedding anniversary?',
        'rating': 4.1
    },
    {
        'name': 'The Da Vinci Code',
        'category': 'Mystery',
        'description': 'Dan Brown\'s fast-paced thriller combining art, history, and conspiracy. A murder in the Louvre leads to a trail of clues hidden in the works of Da Vinci.',
        'rating': 4.0
    },
    
    # Fantasy
    {
        'name': 'The Hobbit',
        'category': 'Fantasy',
        'description': 'J.R.R. Tolkien\'s enchanting tale of Bilbo Baggins and his unexpected journey to reclaim a treasure guarded by the dragon Smaug.',
        'rating': 4.7
    },
    {
        'name': 'Harry Potter and the Sorcerer\'s Stone',
        'category': 'Fantasy',
        'description': 'J.K. Rowling\'s magical beginning to the beloved series. A young boy discovers he\'s a wizard and enters a world of magic and adventure.',
        'rating': 4.8
    },
    {
        'name': 'A Game of Thrones',
        'category': 'Fantasy',
        'description': 'George R.R. Martin\'s epic fantasy of political intrigue, warfare, and dragons in the Seven Kingdoms of Westeros.',
        'rating': 4.6
    },
    
    # Non-Fiction
    {
        'name': 'Sapiens',
        'category': 'Non-Fiction',
        'description': 'Yuval Noah Harari\'s exploration of human history from the Stone Age to the modern age, examining how Homo sapiens came to dominate the world.',
        'rating': 4.5
    },
    {
        'name': 'Educated',
        'category': 'Non-Fiction',
        'description': 'Tara Westover\'s powerful memoir about a woman who leaves her survivalist family to pursue education, eventually earning a PhD from Cambridge.',
        'rating': 4.6
    },
    {
        'name': 'The Immortal Life of Henrietta Lacks',
        'category': 'Non-Fiction',
        'description': 'Rebecca Skloot\'s fascinating account of the woman whose cells were taken without her knowledge and became one of medicine\'s most important tools.',
        'rating': 4.5
    },
    
    # Classic Literature
    {
        'name': 'Moby-Dick',
        'category': 'Classic',
        'description': 'Herman Melville\'s epic tale of Captain Ahab\'s obsessive quest to hunt the white whale. A meditation on obsession, fate, and the nature of evil.',
        'rating': 4.0
    },
    {
        'name': 'Jane Eyre',
        'category': 'Classic',
        'description': 'Charlotte Brontë\'s groundbreaking novel following an orphan girl who becomes a governess and falls in love with her mysterious employer.',
        'rating': 4.5
    },
    {
        'name': 'The Catcher in the Rye',
        'category': 'Classic',
        'description': 'J.D. Salinger\'s iconic coming-of-age story following teenager Holden Caulfield through New York City as he grapples with identity and belonging.',
        'rating': 4.1
    },
]

# Create the books
print("Creating 20 books...")
for book_info in books_data:
    book = Book.objects.create(**book_info)
    print(f"Created: {book.name} ({book.category}) - Rating: {book.rating}")

print(f"\nSuccessfully created {Book.objects.count()} books!")
print("\nYou can now run the server with: python manage.py runserver")
print("Visit http://127.0.0.1:8000/ to see the book library")
