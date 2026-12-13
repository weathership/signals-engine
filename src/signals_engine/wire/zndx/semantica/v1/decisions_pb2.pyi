from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CausalDirection(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CAUSAL_DIRECTION_UNSPECIFIED: _ClassVar[CausalDirection]
    CAUSAL_DIRECTION_UPSTREAM: _ClassVar[CausalDirection]
    CAUSAL_DIRECTION_DOWNSTREAM: _ClassVar[CausalDirection]

class PolicyResult(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    POLICY_RESULT_UNSPECIFIED: _ClassVar[PolicyResult]
    POLICY_RESULT_CHECKED: _ClassVar[PolicyResult]
    POLICY_RESULT_PASSED: _ClassVar[PolicyResult]
    POLICY_RESULT_BLOCKED: _ClassVar[PolicyResult]
    POLICY_RESULT_EXCEPTION: _ClassVar[PolicyResult]
CAUSAL_DIRECTION_UNSPECIFIED: CausalDirection
CAUSAL_DIRECTION_UPSTREAM: CausalDirection
CAUSAL_DIRECTION_DOWNSTREAM: CausalDirection
POLICY_RESULT_UNSPECIFIED: PolicyResult
POLICY_RESULT_CHECKED: PolicyResult
POLICY_RESULT_PASSED: PolicyResult
POLICY_RESULT_BLOCKED: PolicyResult
POLICY_RESULT_EXCEPTION: PolicyResult

class Decision(_message.Message):
    __slots__ = ("decision_id", "category", "scenario", "reasoning", "outcome", "confidence", "timestamp", "decision_maker", "caller_project", "caller_agent", "run_id", "tx_id", "policy_id", "policy_result", "extra")
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    SCENARIO_FIELD_NUMBER: _ClassVar[int]
    REASONING_FIELD_NUMBER: _ClassVar[int]
    OUTCOME_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    DECISION_MAKER_FIELD_NUMBER: _ClassVar[int]
    CALLER_PROJECT_FIELD_NUMBER: _ClassVar[int]
    CALLER_AGENT_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    TX_ID_FIELD_NUMBER: _ClassVar[int]
    POLICY_ID_FIELD_NUMBER: _ClassVar[int]
    POLICY_RESULT_FIELD_NUMBER: _ClassVar[int]
    EXTRA_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    category: str
    scenario: str
    reasoning: str
    outcome: str
    confidence: float
    timestamp: str
    decision_maker: str
    caller_project: str
    caller_agent: str
    run_id: str
    tx_id: str
    policy_id: str
    policy_result: PolicyResult
    extra: _struct_pb2.Struct
    def __init__(self, decision_id: _Optional[str] = ..., category: _Optional[str] = ..., scenario: _Optional[str] = ..., reasoning: _Optional[str] = ..., outcome: _Optional[str] = ..., confidence: _Optional[float] = ..., timestamp: _Optional[str] = ..., decision_maker: _Optional[str] = ..., caller_project: _Optional[str] = ..., caller_agent: _Optional[str] = ..., run_id: _Optional[str] = ..., tx_id: _Optional[str] = ..., policy_id: _Optional[str] = ..., policy_result: _Optional[_Union[PolicyResult, str]] = ..., extra: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

class ListDecisionsRequest(_message.Message):
    __slots__ = ("category", "skip", "limit")
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    SKIP_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    category: str
    skip: int
    limit: int
    def __init__(self, category: _Optional[str] = ..., skip: _Optional[int] = ..., limit: _Optional[int] = ...) -> None: ...

class ListDecisionsResponse(_message.Message):
    __slots__ = ("decisions",)
    DECISIONS_FIELD_NUMBER: _ClassVar[int]
    decisions: _containers.RepeatedCompositeFieldContainer[Decision]
    def __init__(self, decisions: _Optional[_Iterable[_Union[Decision, _Mapping]]] = ...) -> None: ...

class CausalDistanceRequest(_message.Message):
    __slots__ = ("source", "target")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    source: str
    target: str
    def __init__(self, source: _Optional[str] = ..., target: _Optional[str] = ...) -> None: ...

class WeakestLink(_message.Message):
    __slots__ = ("source", "target", "edge_weight")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    EDGE_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    source: str
    target: str
    edge_weight: float
    def __init__(self, source: _Optional[str] = ..., target: _Optional[str] = ..., edge_weight: _Optional[float] = ...) -> None: ...

class CausalDistance(_message.Message):
    __slots__ = ("source_id", "target_id", "causal_path", "causal_hop_count", "intermediate_decisions", "confidence_decay", "weakest_link", "interpretation")
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    CAUSAL_PATH_FIELD_NUMBER: _ClassVar[int]
    CAUSAL_HOP_COUNT_FIELD_NUMBER: _ClassVar[int]
    INTERMEDIATE_DECISIONS_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_DECAY_FIELD_NUMBER: _ClassVar[int]
    WEAKEST_LINK_FIELD_NUMBER: _ClassVar[int]
    INTERPRETATION_FIELD_NUMBER: _ClassVar[int]
    source_id: str
    target_id: str
    causal_path: _containers.RepeatedScalarFieldContainer[str]
    causal_hop_count: int
    intermediate_decisions: _containers.RepeatedScalarFieldContainer[str]
    confidence_decay: float
    weakest_link: WeakestLink
    interpretation: str
    def __init__(self, source_id: _Optional[str] = ..., target_id: _Optional[str] = ..., causal_path: _Optional[_Iterable[str]] = ..., causal_hop_count: _Optional[int] = ..., intermediate_decisions: _Optional[_Iterable[str]] = ..., confidence_decay: _Optional[float] = ..., weakest_link: _Optional[_Union[WeakestLink, _Mapping]] = ..., interpretation: _Optional[str] = ...) -> None: ...

class SearchPrecedentsRequest(_message.Message):
    __slots__ = ("scenario", "limit")
    SCENARIO_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    scenario: str
    limit: int
    def __init__(self, scenario: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class PrecedentHit(_message.Message):
    __slots__ = ("decision", "similarity", "similarity_present")
    DECISION_FIELD_NUMBER: _ClassVar[int]
    SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    SIMILARITY_PRESENT_FIELD_NUMBER: _ClassVar[int]
    decision: Decision
    similarity: float
    similarity_present: bool
    def __init__(self, decision: _Optional[_Union[Decision, _Mapping]] = ..., similarity: _Optional[float] = ..., similarity_present: _Optional[bool] = ...) -> None: ...

class SearchPrecedentsResponse(_message.Message):
    __slots__ = ("hits",)
    HITS_FIELD_NUMBER: _ClassVar[int]
    hits: _containers.RepeatedCompositeFieldContainer[PrecedentHit]
    def __init__(self, hits: _Optional[_Iterable[_Union[PrecedentHit, _Mapping]]] = ...) -> None: ...

class GetDecisionRequest(_message.Message):
    __slots__ = ("decision_id",)
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    def __init__(self, decision_id: _Optional[str] = ...) -> None: ...

class ChainRequest(_message.Message):
    __slots__ = ("decision_id", "direction", "max_depth")
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    MAX_DEPTH_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    direction: CausalDirection
    max_depth: int
    def __init__(self, decision_id: _Optional[str] = ..., direction: _Optional[_Union[CausalDirection, str]] = ..., max_depth: _Optional[int] = ...) -> None: ...

class CausalStep(_message.Message):
    __slots__ = ("id", "type", "content", "relationship", "hop", "scenario", "reasoning", "outcome", "confidence", "decision_maker", "caller_project", "run_id", "tx_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    RELATIONSHIP_FIELD_NUMBER: _ClassVar[int]
    HOP_FIELD_NUMBER: _ClassVar[int]
    SCENARIO_FIELD_NUMBER: _ClassVar[int]
    REASONING_FIELD_NUMBER: _ClassVar[int]
    OUTCOME_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    DECISION_MAKER_FIELD_NUMBER: _ClassVar[int]
    CALLER_PROJECT_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    TX_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    type: str
    content: str
    relationship: str
    hop: int
    scenario: str
    reasoning: str
    outcome: str
    confidence: float
    decision_maker: str
    caller_project: str
    run_id: str
    tx_id: str
    def __init__(self, id: _Optional[str] = ..., type: _Optional[str] = ..., content: _Optional[str] = ..., relationship: _Optional[str] = ..., hop: _Optional[int] = ..., scenario: _Optional[str] = ..., reasoning: _Optional[str] = ..., outcome: _Optional[str] = ..., confidence: _Optional[float] = ..., decision_maker: _Optional[str] = ..., caller_project: _Optional[str] = ..., run_id: _Optional[str] = ..., tx_id: _Optional[str] = ...) -> None: ...

class ChainResponse(_message.Message):
    __slots__ = ("decision_id", "direction", "chain")
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    CHAIN_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    direction: CausalDirection
    chain: _containers.RepeatedCompositeFieldContainer[CausalStep]
    def __init__(self, decision_id: _Optional[str] = ..., direction: _Optional[_Union[CausalDirection, str]] = ..., chain: _Optional[_Iterable[_Union[CausalStep, _Mapping]]] = ...) -> None: ...

class ExplainRequest(_message.Message):
    __slots__ = ("decision_id", "max_depth")
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    MAX_DEPTH_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    max_depth: int
    def __init__(self, decision_id: _Optional[str] = ..., max_depth: _Optional[int] = ...) -> None: ...

class ExplainResponse(_message.Message):
    __slots__ = ("decision_id", "upstream", "downstream", "total_connections")
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    UPSTREAM_FIELD_NUMBER: _ClassVar[int]
    DOWNSTREAM_FIELD_NUMBER: _ClassVar[int]
    TOTAL_CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    upstream: _containers.RepeatedCompositeFieldContainer[CausalStep]
    downstream: _containers.RepeatedCompositeFieldContainer[CausalStep]
    total_connections: int
    def __init__(self, decision_id: _Optional[str] = ..., upstream: _Optional[_Iterable[_Union[CausalStep, _Mapping]]] = ..., downstream: _Optional[_Iterable[_Union[CausalStep, _Mapping]]] = ..., total_connections: _Optional[int] = ...) -> None: ...

class RecordDecisionRequest(_message.Message):
    __slots__ = ("category", "scenario", "reasoning", "outcome", "confidence", "decision_maker", "entities", "caused_by", "relationship", "policy_id", "policy_result")
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    SCENARIO_FIELD_NUMBER: _ClassVar[int]
    REASONING_FIELD_NUMBER: _ClassVar[int]
    OUTCOME_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    DECISION_MAKER_FIELD_NUMBER: _ClassVar[int]
    ENTITIES_FIELD_NUMBER: _ClassVar[int]
    CAUSED_BY_FIELD_NUMBER: _ClassVar[int]
    RELATIONSHIP_FIELD_NUMBER: _ClassVar[int]
    POLICY_ID_FIELD_NUMBER: _ClassVar[int]
    POLICY_RESULT_FIELD_NUMBER: _ClassVar[int]
    category: str
    scenario: str
    reasoning: str
    outcome: str
    confidence: float
    decision_maker: str
    entities: _containers.RepeatedScalarFieldContainer[str]
    caused_by: str
    relationship: str
    policy_id: str
    policy_result: PolicyResult
    def __init__(self, category: _Optional[str] = ..., scenario: _Optional[str] = ..., reasoning: _Optional[str] = ..., outcome: _Optional[str] = ..., confidence: _Optional[float] = ..., decision_maker: _Optional[str] = ..., entities: _Optional[_Iterable[str]] = ..., caused_by: _Optional[str] = ..., relationship: _Optional[str] = ..., policy_id: _Optional[str] = ..., policy_result: _Optional[_Union[PolicyResult, str]] = ...) -> None: ...

class LinkDecisionsRequest(_message.Message):
    __slots__ = ("source_id", "target_id", "relationship")
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    RELATIONSHIP_FIELD_NUMBER: _ClassVar[int]
    source_id: str
    target_id: str
    relationship: str
    def __init__(self, source_id: _Optional[str] = ..., target_id: _Optional[str] = ..., relationship: _Optional[str] = ...) -> None: ...

class LinkDecisionsResponse(_message.Message):
    __slots__ = ("source_id", "target_id", "relationship")
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    RELATIONSHIP_FIELD_NUMBER: _ClassVar[int]
    source_id: str
    target_id: str
    relationship: str
    def __init__(self, source_id: _Optional[str] = ..., target_id: _Optional[str] = ..., relationship: _Optional[str] = ...) -> None: ...

class PrecedentsRequest(_message.Message):
    __slots__ = ("decision_id", "limit")
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    limit: int
    def __init__(self, decision_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ComplianceRequest(_message.Message):
    __slots__ = ("decision_id",)
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    def __init__(self, decision_id: _Optional[str] = ...) -> None: ...

class Violation(_message.Message):
    __slots__ = ("policy_id", "type", "metadata")
    POLICY_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    policy_id: str
    type: str
    metadata: _struct_pb2.Struct
    def __init__(self, policy_id: _Optional[str] = ..., type: _Optional[str] = ..., metadata: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

class ComplianceResponse(_message.Message):
    __slots__ = ("decision_id", "compliant", "violations")
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    COMPLIANT_FIELD_NUMBER: _ClassVar[int]
    VIOLATIONS_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    compliant: bool
    violations: _containers.RepeatedCompositeFieldContainer[Violation]
    def __init__(self, decision_id: _Optional[str] = ..., compliant: _Optional[bool] = ..., violations: _Optional[_Iterable[_Union[Violation, _Mapping]]] = ...) -> None: ...
