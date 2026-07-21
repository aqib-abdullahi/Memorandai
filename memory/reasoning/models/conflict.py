from dataclasses import dataclass
from memory.reasoning.models.evidence import Evidence


@dataclass
class Conflict:
    
    left: Evidence
    right: Evidence
    reason: str
    confidence: float = 1.0