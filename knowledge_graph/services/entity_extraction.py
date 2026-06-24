import re

class EntityExtractionService:
    
    def extract(self, text:str):
        
        entities = []
        
        matches = re.findall(
            r"\b[A-Z][a-zA-Z]+\b",
            text
        )
        
        for match in matches:
            entities.append({
                "name": match,
                "type": "unknowwn"
            })
        
        return entities