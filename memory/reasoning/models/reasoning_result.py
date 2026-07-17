from dataclasses import dataclass, field
from memory.reasoning.models.evidence import Evidence


@dataclass
class ReasoningResult:
    
    query: str
    evidence: list[Evidence] = field(default_factory=list)
    summary: str = ""
    confidence: float = 0.0
    execution_time: float = 0.0