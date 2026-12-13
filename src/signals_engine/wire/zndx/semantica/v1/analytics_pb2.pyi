from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AnalyticsRequest(_message.Message):
    __slots__ = ("metrics",)
    METRICS_FIELD_NUMBER: _ClassVar[int]
    metrics: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, metrics: _Optional[_Iterable[str]] = ...) -> None: ...

class AnalyticsResponse(_message.Message):
    __slots__ = ("centrality", "community", "connectivity", "partial")
    CENTRALITY_FIELD_NUMBER: _ClassVar[int]
    COMMUNITY_FIELD_NUMBER: _ClassVar[int]
    CONNECTIVITY_FIELD_NUMBER: _ClassVar[int]
    PARTIAL_FIELD_NUMBER: _ClassVar[int]
    centrality: _struct_pb2.Struct
    community: _struct_pb2.Struct
    connectivity: _struct_pb2.Struct
    partial: bool
    def __init__(self, centrality: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., community: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., connectivity: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., partial: _Optional[bool] = ...) -> None: ...

class ValidateAnalyticsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ValidationIssue(_message.Message):
    __slots__ = ("severity", "message", "node_id", "edge_source", "edge_target")
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    EDGE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    EDGE_TARGET_FIELD_NUMBER: _ClassVar[int]
    severity: str
    message: str
    node_id: str
    edge_source: str
    edge_target: str
    def __init__(self, severity: _Optional[str] = ..., message: _Optional[str] = ..., node_id: _Optional[str] = ..., edge_source: _Optional[str] = ..., edge_target: _Optional[str] = ...) -> None: ...

class ValidationReport(_message.Message):
    __slots__ = ("valid", "error_count", "warning_count", "issues")
    VALID_FIELD_NUMBER: _ClassVar[int]
    ERROR_COUNT_FIELD_NUMBER: _ClassVar[int]
    WARNING_COUNT_FIELD_NUMBER: _ClassVar[int]
    ISSUES_FIELD_NUMBER: _ClassVar[int]
    valid: bool
    error_count: int
    warning_count: int
    issues: _containers.RepeatedCompositeFieldContainer[ValidationIssue]
    def __init__(self, valid: _Optional[bool] = ..., error_count: _Optional[int] = ..., warning_count: _Optional[int] = ..., issues: _Optional[_Iterable[_Union[ValidationIssue, _Mapping]]] = ...) -> None: ...
