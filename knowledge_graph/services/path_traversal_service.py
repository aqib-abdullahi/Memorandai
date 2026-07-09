from collections import deque
from knowledge_graph.models import EntityRelationship


class PathTraversalService:

    def expand(self, start_entity, max_depth=2):
        
        queue = deque()
        queue.append((start_entity, [], 0,))

        visited = {start_entity.id}
        results = []

        while queue:
            current_entity, current_path, depth = (
                queue.popleft()
            )

            if depth >= max_depth:
                continue

            relationships = (
                EntityRelationship.objects.filter(
                    source_entity=current_entity
                ).select_related(
                    "relationship",
                    "target_entity",
                )
            )

            for edge in relationships:

                target = edge.target_entity
                if target.id in visited:
                    continue

                visited.add(target.id)
                new_path = current_path + [
                    {
                        "source": edge.source_entity,
                        "relationship": edge.relationship,
                        "target": edge.target_entity,
                    }
                ]

                results.append(
                    {
                        "seed": start_entity,
                        "entity": target,
                        "depth": depth + 1,
                        "path": new_path,
                        "hop_count": len(new_path),
                        "edge": edge,
                    }
                )
                queue.append((target, new_path, depth + 1))

        return results