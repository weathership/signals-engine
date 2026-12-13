from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DistanceEventType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DISTANCE_EVENT_UNSPECIFIED: _ClassVar[DistanceEventType]
    DISTANCE_EVENT_CONVERGENCE: _ClassVar[DistanceEventType]
    DISTANCE_EVENT_DIVERGENCE: _ClassVar[DistanceEventType]
    DISTANCE_EVENT_DISCONNECTED: _ClassVar[DistanceEventType]
    DISTANCE_EVENT_RECONNECTED: _ClassVar[DistanceEventType]
DISTANCE_EVENT_UNSPECIFIED: DistanceEventType
DISTANCE_EVENT_CONVERGENCE: DistanceEventType
DISTANCE_EVENT_DIVERGENCE: DistanceEventType
DISTANCE_EVENT_DISCONNECTED: DistanceEventType
DISTANCE_EVENT_RECONNECTED: DistanceEventType

class SnapshotRequest(_message.Message):
    __slots__ = ("at",)
    AT_FIELD_NUMBER: _ClassVar[int]
    at: str
    def __init__(self, at: _Optional[str] = ...) -> None: ...

class SnapshotResponse(_message.Message):
    __slots__ = ("timestamp", "active_node_ids", "active_node_count")
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_NODE_IDS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_NODE_COUNT_FIELD_NUMBER: _ClassVar[int]
    timestamp: str
    active_node_ids: _containers.RepeatedScalarFieldContainer[str]
    active_node_count: int
    def __init__(self, timestamp: _Optional[str] = ..., active_node_ids: _Optional[_Iterable[str]] = ..., active_node_count: _Optional[int] = ...) -> None: ...

class DiffRequest(_message.Message):
    __slots__ = ("from_time", "to_time")
    FROM_TIME_FIELD_NUMBER: _ClassVar[int]
    TO_TIME_FIELD_NUMBER: _ClassVar[int]
    from_time: str
    to_time: str
    def __init__(self, from_time: _Optional[str] = ..., to_time: _Optional[str] = ...) -> None: ...

class DiffResponse(_message.Message):
    __slots__ = ("from_time", "to_time", "added_nodes", "removed_nodes")
    FROM_TIME_FIELD_NUMBER: _ClassVar[int]
    TO_TIME_FIELD_NUMBER: _ClassVar[int]
    ADDED_NODES_FIELD_NUMBER: _ClassVar[int]
    REMOVED_NODES_FIELD_NUMBER: _ClassVar[int]
    from_time: str
    to_time: str
    added_nodes: _containers.RepeatedScalarFieldContainer[str]
    removed_nodes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, from_time: _Optional[str] = ..., to_time: _Optional[str] = ..., added_nodes: _Optional[_Iterable[str]] = ..., removed_nodes: _Optional[_Iterable[str]] = ...) -> None: ...

class PatternsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PatternsResponse(_message.Message):
    __slots__ = ("patterns",)
    PATTERNS_FIELD_NUMBER: _ClassVar[int]
    patterns: _containers.RepeatedCompositeFieldContainer[_struct_pb2.Struct]
    def __init__(self, patterns: _Optional[_Iterable[_Union[_struct_pb2.Struct, _Mapping]]] = ...) -> None: ...

class BoundsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BoundsResponse(_message.Message):
    __slots__ = ("min", "max")
    MIN_FIELD_NUMBER: _ClassVar[int]
    MAX_FIELD_NUMBER: _ClassVar[int]
    min: str
    max: str
    def __init__(self, min: _Optional[str] = ..., max: _Optional[str] = ...) -> None: ...

class DistanceHistoryRequest(_message.Message):
    __slots__ = ("source", "target", "metric")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    METRIC_FIELD_NUMBER: _ClassVar[int]
    source: str
    target: str
    metric: str
    def __init__(self, source: _Optional[str] = ..., target: _Optional[str] = ..., metric: _Optional[str] = ...) -> None: ...

class DistanceSnapshot(_message.Message):
    __slots__ = ("timestamp", "hop_count", "distance_band")
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    HOP_COUNT_FIELD_NUMBER: _ClassVar[int]
    DISTANCE_BAND_FIELD_NUMBER: _ClassVar[int]
    timestamp: str
    hop_count: int
    distance_band: str
    def __init__(self, timestamp: _Optional[str] = ..., hop_count: _Optional[int] = ..., distance_band: _Optional[str] = ...) -> None: ...

class DistanceEvent(_message.Message):
    __slots__ = ("timestamp", "event_type", "hop_count_before", "hop_count_after", "description")
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    HOP_COUNT_BEFORE_FIELD_NUMBER: _ClassVar[int]
    HOP_COUNT_AFTER_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    timestamp: str
    event_type: DistanceEventType
    hop_count_before: int
    hop_count_after: int
    description: str
    def __init__(self, timestamp: _Optional[str] = ..., event_type: _Optional[_Union[DistanceEventType, str]] = ..., hop_count_before: _Optional[int] = ..., hop_count_after: _Optional[int] = ..., description: _Optional[str] = ...) -> None: ...

class DistanceHistoryResponse(_message.Message):
    __slots__ = ("source_id", "target_id", "metric", "history", "events")
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    METRIC_FIELD_NUMBER: _ClassVar[int]
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    source_id: str
    target_id: str
    metric: str
    history: _containers.RepeatedCompositeFieldContainer[DistanceSnapshot]
    events: _containers.RepeatedCompositeFieldContainer[DistanceEvent]
    def __init__(self, source_id: _Optional[str] = ..., target_id: _Optional[str] = ..., metric: _Optional[str] = ..., history: _Optional[_Iterable[_Union[DistanceSnapshot, _Mapping]]] = ..., events: _Optional[_Iterable[_Union[DistanceEvent, _Mapping]]] = ...) -> None: ...
