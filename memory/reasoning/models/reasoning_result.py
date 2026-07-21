from dataclasses import dataclass, field
from memory.reasoning.models.evidence import Evidence
from memory.reasoning.models.conflict import Conflict


@dataclass
class ReasoningResult:
    
    query: str
    evidence: list[Evidence] = field(default_factory=list)
    summary: str = ""
    confidence: float = 0.0
    execution_time: float = 0.0
    retrieved_count: int = 0
    graph_expansion_count: int = 0
    conflicts: list[Conflict] = field(
        default_factory=list
    )