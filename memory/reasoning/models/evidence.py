from dataclasses import dataclass, field
from memory.models import Memory
from datetime import datetime

@dataclass
class Evidence:
    
    memory_id: str
    memory: Memory
    content: str
    retrieval_type: str
    score: float | None = None
    confidence: float = 1.0
    importance: float = 0.0
    timestamp: datetime | None = None
    source: str | None = None
    depth: int | None = None
    seed_entity: object | None = None
    path: list = field(default_factory=list)
    explanation: str = ""
    final_score: float = 0.0