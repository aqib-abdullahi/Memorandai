import spacy

from knowledge_graph.models import EntityRelationship, Relationship
from knowledge_graph.services.entity_service import EntityService
from knowledge_graph.services.relationship_service import RelationshipService


class RelationshipExtractionService:
    
    def __init__(self):
        
        self.nlp = spacy.load(
            "en_core_web_sm"
        )
        
    def extract(self, text):
        
        doc = self.nlp(text)
        
        relationships = []
        
        for token in doc:
            
            if token.dep_ != "ROOT":
                continue
            
            subject =  None
            obj = None
            
            for child in token.children:
                
                if child.dep_ in (
                    "nsubj",
                    "nsubjpass"
                ):
                    subject = child.text
                
                elif child.dep_ in (
                    "dobj",
                    "pobj",
                    "attr"
                ):
                    obj = child.text
            
            if subject and obj:
                
                relationships.append(
                    {
                        "source": subject,
                        "relationship": token.lemma_,
                        "target": obj,
                    }
                )
                
        return relationships
    
    def process_memory(self, memory):
        
        relationships = self.extract(memory.content_record.content)
        
        namespace = memory.namespace
        
        for item in relationships:
            source = (
                EntityService.find_entity(
                    namespace,
                    item["source"]
                )
            )
            
            target = (
                EntityService.find_entity(
                    namespace,
                    item["target"]
                )
            )
            
            if not source or not target:
                continue
            
            relationship = (
                RelationshipService.get_or_create(
                    item["relationship"]
                )
            )
            
            EntityRelationship.objects.get_or_create(
                source_entity=source,
                relationship=relationship,
                target_entity=target,
                defaults={
                    "memory": memory
                },
            )
        
        return relationships