# from django.db import models
# from core.models import BaseModel
# from pgvector.django import VectorField


# class Entity(BaseModel):
    
#     namespace = models.ForeignKey("namespaces.Namespace",
#                                   on_delete=models.CASCADE)
    
#     name = models.CharField(max_length=255)
#     entity_type = models.CharField(max_length=100)
#     metadata = models.JSONField(default=dict, blank=True)
#     embedding_vector = VectorField(dimensions=384, null=True)
    
#     class Meta:
#         db_table = "knowledge_graph_entities"
        
#         indexes = [
#             models.Index(fields=["name"]),
#             models.Index(fields=["entity_type"])
#         ]
        
#         unique_together = (
#             "namespace",
#             "name",
#             "entity_type",
#         )
    
#     def __str__(self):
#         return f"{self.name} ({self.entity_type})"

# class Relationship(BaseModel):
    
#     namespace = models.ForeignKey("namespaces.Namespace",
#                                   on_delete=models.CASCADE,
#                                   related_name="relationships")
#     source_entity = models.ForeignKey(Entity,
#                                       related_name="outgoing_relationships",
#                                       on_delete=models.CASCADE)
#     target_entity = models.ForeignKey(Entity,
#                                       related_name="incoming_relationships",
#                                       on_delete=models.CASCADE)
#     relationship_type = models.CharField(max_length=100)
#     confidence = models.FloatField(default=1.0)
#     metadata = models.JSONField(default=dict, blank=True)
    
#     class Meta:
#         db_table = "knowledge_graph_relationships"
        
#         indexes = [
#             models.Index(fields=["relationship_type"]),
#             models.Index(fields=["source_entity"]),
#             models.Index(fields=["target_entity"]),
#         ]
    
#     def __str__(self):
#         return (
#             f"{self.source_entity.name} "
#             f"-[{self.relationship_type}]-> "
#             f"{self.target_entity.name}"
#         )