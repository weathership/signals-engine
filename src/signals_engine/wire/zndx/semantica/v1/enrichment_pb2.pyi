from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ExtractRequest(_message.Message):
    __slots__ = ("text",)
    TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    def __init__(self, text: _Optional[str] = ...) -> None: ...

class ExtractResponse(_message.Message):
    __slots__ = ("entities", "relations")
    ENTITIES_FIELD_NUMBER: _ClassVar[int]
    RELATIONS_FIELD_NUMBER: _ClassVar[int]
    entities: _containers.RepeatedCompositeFieldContainer[_struct_pb2.Struct]
    relations: _containers.RepeatedCompositeFieldContainer[_struct_pb2.Struct]
    def __init__(self, entities: _Optional[_Iterable[_Union[_struct_pb2.Struct, _Mapping]]] = ..., relations: _Optional[_Iterable[_Union[_struct_pb2.Struct, _Mapping]]] = ...) -> None: ...

class PredictLinksRequest(_message.Message):
    __slots__ = ("node_id", "top_n", "candidate_type", "min_score")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    TOP_N_FIELD_NUMBER: _ClassVar[int]
    CANDIDATE_TYPE_FIELD_NUMBER: _ClassVar[int]
    MIN_SCORE_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    top_n: int
    candidate_type: str
    min_score: float
    def __init__(self, node_id: _Optional[str] = ..., top_n: _Optional[int] = ..., candidate_type: _Optional[str] = ..., min_score: _Optional[float] = ...) -> None: ...

class Prediction(_message.Message):
    __slots__ = ("target", "score", "type", "label")
    TARGET_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    target: str
    score: float
    type: str
    label: str
    def __init__(self, target: _Optional[str] = ..., score: _Optional[float] = ..., type: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class PredictLinksResponse(_message.Message):
    __slots__ = ("node_id", "predictions")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    PREDICTIONS_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    predictions: _containers.RepeatedCompositeFieldContainer[Prediction]
    def __init__(self, node_id: _Optional[str] = ..., predictions: _Optional[_Iterable[_Union[Prediction, _Mapping]]] = ...) -> None: ...

class DedupRequest(_message.Message):
    __slots__ = ("threshold",)
    THRESHOLD_FIELD_NUMBER: _ClassVar[int]
    threshold: float
    def __init__(self, threshold: _Optional[float] = ...) -> None: ...

class DuplicatePair(_message.Message):
    __slots__ = ("entity_a_id", "entity_a_object", "entity_b_id", "entity_b_object", "similarity", "score")
    ENTITY_A_ID_FIELD_NUMBER: _ClassVar[int]
    ENTITY_A_OBJECT_FIELD_NUMBER: _ClassVar[int]
    ENTITY_B_ID_FIELD_NUMBER: _ClassVar[int]
    ENTITY_B_OBJECT_FIELD_NUMBER: _ClassVar[int]
    SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    entity_a_id: str
    entity_a_object: _struct_pb2.Struct
    entity_b_id: str
    entity_b_object: _struct_pb2.Struct
    similarity: float
    score: float
    def __init__(self, entity_a_id: _Optional[str] = ..., entity_a_object: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., entity_b_id: _Optional[str] = ..., entity_b_object: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., similarity: _Optional[float] = ..., score: _Optional[float] = ...) -> None: ...

class DedupResponse(_message.Message):
    __slots__ = ("duplicates", "total_flagged")
    DUPLICATES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FLAGGED_FIELD_NUMBER: _ClassVar[int]
    duplicates: _containers.RepeatedCompositeFieldContainer[DuplicatePair]
    total_flagged: int
    def __init__(self, duplicates: _Optional[_Iterable[_Union[DuplicatePair, _Mapping]]] = ..., total_flagged: _Optional[int] = ...) -> None: ...

class ReasonRequest(_message.Message):
    __slots__ = ("facts", "rules", "mode", "apply_to_graph", "inferred_edge_type")
    FACTS_FIELD_NUMBER: _ClassVar[int]
    RULES_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    APPLY_TO_GRAPH_FIELD_NUMBER: _ClassVar[int]
    INFERRED_EDGE_TYPE_FIELD_NUMBER: _ClassVar[int]
    facts: _containers.RepeatedScalarFieldContainer[str]
    rules: _containers.RepeatedScalarFieldContainer[str]
    mode: str
    apply_to_graph: bool
    inferred_edge_type: str
    def __init__(self, facts: _Optional[_Iterable[str]] = ..., rules: _Optional[_Iterable[str]] = ..., mode: _Optional[str] = ..., apply_to_graph: _Optional[bool] = ..., inferred_edge_type: _Optional[str] = ...) -> None: ...

class ReasonResponse(_message.Message):
    __slots__ = ("inferred_facts", "rules_fired", "added_edges", "mutated")
    INFERRED_FACTS_FIELD_NUMBER: _ClassVar[int]
    RULES_FIRED_FIELD_NUMBER: _ClassVar[int]
    ADDED_EDGES_FIELD_NUMBER: _ClassVar[int]
    MUTATED_FIELD_NUMBER: _ClassVar[int]
    inferred_facts: _containers.RepeatedScalarFieldContainer[str]
    rules_fired: int
    added_edges: int
    mutated: bool
    def __init__(self, inferred_facts: _Optional[_Iterable[str]] = ..., rules_fired: _Optional[int] = ..., added_edges: _Optional[int] = ..., mutated: _Optional[bool] = ...) -> None: ...

class MergeRequest(_message.Message):
    __slots__ = ("primary_id", "duplicate_ids")
    PRIMARY_ID_FIELD_NUMBER: _ClassVar[int]
    DUPLICATE_IDS_FIELD_NUMBER: _ClassVar[int]
    primary_id: str
    duplicate_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, primary_id: _Optional[str] = ..., duplicate_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class MergeResponse(_message.Message):
    __slots__ = ("merged_into", "removed_ids", "edges_updated")
    MERGED_INTO_FIELD_NUMBER: _ClassVar[int]
    REMOVED_IDS_FIELD_NUMBER: _ClassVar[int]
    EDGES_UPDATED_FIELD_NUMBER: _ClassVar[int]
    merged_into: str
    removed_ids: _containers.RepeatedScalarFieldContainer[str]
    edges_updated: int
    def __init__(self, merged_into: _Optional[str] = ..., removed_ids: _Optional[_Iterable[str]] = ..., edges_updated: _Optional[int] = ...) -> None: ...
