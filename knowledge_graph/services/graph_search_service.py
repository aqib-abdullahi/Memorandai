from django.db.models import Q
from knowledge_graph.models import Entity


class GraphSearchService:
    
    def find_by_name(self, namespace, name):
        """
        Exact entity lookup
        """
        return Entity.objects.filter(
            namespace=namespace,
            name__iexact=name,
        ).first()
    
    
    def search(self, namespace, query, entity_type=None):
        """
        Partial search
        """
        
        queryset = Entity.objects.filter(namespace=namespace)
        
        if entity_type:
            queryset = queryset.filter(
                entity_type=entity_type
            )
        
        queryset = queryset.filter(
            Q(name__icontains=query) |
            Q(canonical_name__icontains=query)
        )
        
        return queryset.order_by("name")