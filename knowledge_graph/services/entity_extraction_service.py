import spacy
from knowledge_graph.choices.entity import (
    EntityType as GraphEntityType
)
from knowledge_graph.services.entity_service import (
    EntityService
)

from knowledge_graph.services.memory_entity_service import (
    MemoryEntityService
)

class EntityExtractionService:
    
    def __init__(self):
        self.nlp = spacy.load(
            "en_core_web_sm"
        )
    
    ENTITY_MAP = {

        "PERSON": GraphEntityType.PERSON,
        "ORG": GraphEntityType.ORGANIZATION,
        "GPE": GraphEntityType.LOCATION,
        "LOC": GraphEntityType.LOCATION,
        "DATE": GraphEntityType.DATE,
    }
    
    def extract(self, text):
        
        doc = self.nlp(text)
        entities = []
        
        for ent in doc.ents:
            print(ent.text, ent.label_)
            entity_type = (
                self.ENTITY_MAP.get(
                    ent.label_,
                    GraphEntityType.OTHER
                )
            )

            entities.append(
                {
                    "name": ent.text,
                    "entity_type": entity_type
                }
            )
        
        return entities
    
    
    def process_memory(self, memory):
        
        entities = self.extract(
            memory.content_record.content
        )
        
        for item in entities:
            
            entity = (
                EntityService.get_or_create_entity(
                    namespace=memory.namespace,
                    name=item["name"],
                    entity_type=item["entity_type"]
                )
            )
        
            MemoryEntityService.link(memory=memory,
                                     entity=entity
                                    )
        return entities