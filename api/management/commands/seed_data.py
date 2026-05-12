from django.core.management.base import BaseCommand
from api.models import Service, PortfolioItem

class Command(BaseCommand):
    help = 'Seed initial data'

    def handle(self, *args, **options):
        # Initial Services
        services = [
            {
                'title': 'Photo simple', 
                'description': 'Une séance photo rapide et efficace.', 
                'price': 10,
                'image_url': 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?auto=format&fit=crop&q=80'
            },
            {
                'title': 'Vidéo courte', 
                'description': 'Idéal pour vos réseaux sociaux.', 
                'price': 100,
                'image_url': 'https://images.unsplash.com/photo-1574717024653-61fd2cf4d44d?auto=format&fit=crop&q=80'
            },
            {
                'title': 'Vidéo professionnelle', 
                'description': 'Qualité cinéma pour vos projets.', 
                'price': 1000,
                'image_url': 'https://images.unsplash.com/photo-1492691527719-9d1e07e534b4?auto=format&fit=crop&q=80'
            },
            {
                'title': "Couverture d'événements", 
                'description': 'Présence complète pour vos événements.', 
                'price': 0,
                'image_url': 'https://images.unsplash.com/photo-1511795409834-ef04bbd61622?auto=format&fit=crop&q=80'
            },
            {
                'title': 'Mariages', 
                'description': 'Forfait personnalisé pour le plus beau jour de votre vie.', 
                'price': 0,
                'image_url': 'https://images.unsplash.com/photo-1519741497674-611481863552?auto=format&fit=crop&q=80'
            },
        ]

        import requests
        from django.core.files.base import ContentFile
        import os

        for s in services:
            image_url = s.pop('image_url')
            service, created = Service.objects.get_or_create(title=s['title'], defaults=s)
            if created or not service.image:
                try:
                    response = requests.get(image_url)
                    if response.status_code == 200:
                        file_name = os.path.basename(image_url.split('?')[0]) + '.jpg'
                        service.image.save(file_name, ContentFile(response.content), save=True)
                except Exception as e:
                    print(f"Error downloading image for {service.title}: {e}")

        # Portfolio Items
        portfolio_items = [
            {'title': 'Mariage à Marrakech', 'category': 'Wedding', 'url': 'https://images.unsplash.com/photo-1519741497674-611481863552'},
            {'title': 'Soirée Gala Casablanca', 'category': 'Event', 'url': 'https://images.unsplash.com/photo-1511578314322-379afb476865'},
            {'title': 'Portrait Business', 'category': 'Portrait', 'url': 'https://images.unsplash.com/photo-1554151228-14d9def656e4'},
            {'title': 'Cérémonie Traditionnelle', 'category': 'Wedding', 'url': 'https://images.unsplash.com/photo-1511285560929-80b456fea0bc'},
            {'title': 'Festival de Musique', 'category': 'Event', 'url': 'https://images.unsplash.com/photo-1501281668745-f7f57925c3b4'},
            {'title': 'Portrait Mode', 'category': 'Portrait', 'url': 'https://images.unsplash.com/photo-1534528741775-53994a69daeb'},
        ]

        for p in portfolio_items:
            item, created = PortfolioItem.objects.get_or_create(
                title=p['title'], 
                defaults={'category': p['category'], 'description': 'Magnifique capture par Bayaffo Studio.'}
            )
            if created or not item.image:
                try:
                    response = requests.get(p['url'] + '?auto=format&fit=crop&q=80')
                    if response.status_code == 200:
                        file_name = f"portfolio_{item.id}.jpg"
                        item.image.save(file_name, ContentFile(response.content), save=True)
                except Exception as e:
                    print(f"Error downloading image for {item.title}: {e}")

        self.stdout.write(self.style.SUCCESS('Successfully seeded initial data with images'))
