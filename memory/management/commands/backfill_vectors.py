from django.core.management.base import BaseCommand
from memory.models import MemoryContent


class Command(BaseCommand):
    
    def handle(self, *args, **kwargs):
        for content in MemoryContent.objects.all():
            if (
                content.embedding and not content.embedding_vector
            ):
                content.embedding_vector = content.embedding
                
                content.save(
                    update_fields=["embedding_vector"]
                )
        
        self.stdout.write(
            self.style.SUCCESS(
                "Vector migration complete"
            )
        )