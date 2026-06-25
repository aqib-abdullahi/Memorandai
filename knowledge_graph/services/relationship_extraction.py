# import re


# class RelationshipExtractionService:

#     PATTERNS = [
#         (
#             r"(\w+)\s+works at\s+(\w+)",
#             "works_at"
#         ),
#         (
#             r"(\w+)\s+manages\s+(\w+)",
#             "manages"
#         ),
#     ]

#     def extract(
#         self,
#         text: str
#     ):
#         relationships = []

#         for pattern, relationship_type in self.PATTERNS:

#             matches = re.findall(
#                 pattern,
#                 text,
#                 re.IGNORECASE
#             )

#             for source, target in matches:

#                 relationships.append({
#                     "source": source,
#                     "target": target,
#                     "relationship_type": relationship_type
#                 })

#         return relationships