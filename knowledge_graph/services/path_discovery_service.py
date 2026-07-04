from collections import deque
from knowledge_graph.services.graph_traversal_service import (
    GraphTraversalService
)


class PathDiscoveryService:
    
    def shortest_path(self, source_entity, target_entity):
        """
        Find the shortest path between
        two entities using  Breadth first search BFS

        Args:
            source_entity
            target_entity
        """
        
        if source_entity == target_entity:
            return [source_entity]
        
        queue = deque()
        
        queue.append(
            (
                source_entity,
                [source_entity]
            )
        )
        
        visited = {
            source_entity.id
        }
        
        traversal = GraphTraversalService()
        
        while queue:
            current, path = queue.popleft()
            neighbors = traversal.outgoing_entities(current)
            
            for neighbor in neighbors:
                if neighbor.id in visited:
                    continue
                
                new_path = path + [neighbor]
                if neighbor == target_entity:
                    return new_path
                
                visited.add(neighbor.id)
                
                queue.append((neighbor, new_path))
                
        return queue