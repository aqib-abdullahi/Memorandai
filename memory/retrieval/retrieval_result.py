from dataclasses import dataclass, field
from memory.models import Memory


@dataclass
class RetrievalResult:

    memory: Memory
    retrieval_type: str
    score: float | None = None
    # via_entity: str | None = None
    # relationship: str | None = None
    depth: int | None = None
    path: list = field(default_factory=list)