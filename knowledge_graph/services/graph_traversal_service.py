from knowledge_graph.models import EntityRelationship
from collections import deque

class GraphTraversalService:
    
    def neighbors(self, entity):
        """
        Return both incoming and outgoing relationships
        """
        
        return {
            "incoming": self.incoming(entity),
            "outgoing": self.outgoing(entity),
        }
    
    def outgoing(self, entity):
        """
        Return all Outgoing Relationships
        """
        
        return (
            EntityRelationship.objects.filter(
                source_entity=entity
            ).select_related(
                "relationship",
                "target_entity",
            )
        )
    
    def incoming(self, entity):
        """
        Return all Incoming Relationships
        """
        
        return (
            EntityRelationship.objects.filter(
                target_entity=entity
            ).select_related(
                "relationship",
                "source_entity",
            )
        )
    
    def outgoing_entities(self, entity):
        return [
            rel.target_entity
            for rel in self.outgoing(entity)
        ]
    
    def incoming_entities(self, entity):
        return [
            rel.source_entity
            for rel in self.incoming(entity)
        ]
    
    def expand(self, entity, max_depth=2):
        queue = deque([(entity, 0)])

        visited = {entity.id}
        results = []

        while queue:
            current, depth = queue.popleft()

            if depth >= max_depth:
                continue

            # Outgoing
            for rel in self.outgoing(current):
                neighbor = rel.target_entity

                if neighbor.id not in visited:
                    visited.add(neighbor.id)

                    results.append({
                        "source": rel.source_entity,
                        "relationship": rel.relationship,
                        "target": rel.target_entity,
                        "depth": depth + 1,
                    })

                    queue.append((neighbor, depth + 1))

            # Incoming
            for rel in self.incoming(current):
                neighbor = rel.source_entity

                if neighbor.id not in visited:
                    visited.add(neighbor.id)

                    results.append({
                        "source": rel.source_entity,
                        "relationship": rel.relationship,
                        "target": rel.target_entity,
                        "depth": depth + 1,
                    })

                    queue.append((neighbor, depth + 1))

        return results