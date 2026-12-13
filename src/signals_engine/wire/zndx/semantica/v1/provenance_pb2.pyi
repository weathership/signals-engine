from . import types_pb2 as _types_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ProvenanceReportFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROVENANCE_REPORT_UNSPECIFIED: _ClassVar[ProvenanceReportFormat]
    PROVENANCE_REPORT_JSON: _ClassVar[ProvenanceReportFormat]
    PROVENANCE_REPORT_MARKDOWN: _ClassVar[ProvenanceReportFormat]
PROVENANCE_REPORT_UNSPECIFIED: ProvenanceReportFormat
PROVENANCE_REPORT_JSON: ProvenanceReportFormat
PROVENANCE_REPORT_MARKDOWN: ProvenanceReportFormat

class GetLineageRequest(_message.Message):
    __slots__ = ("node_id",)
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    def __init__(self, node_id: _Optional[str] = ...) -> None: ...

class ProvenanceNode(_message.Message):
    __slots__ = ("id", "label", "prov_type", "parent_id", "source_document", "source_location", "source_quote", "confidence", "checksum")
    ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    PROV_TYPE_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_DOCUMENT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_LOCATION_FIELD_NUMBER: _ClassVar[int]
    SOURCE_QUOTE_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    CHECKSUM_FIELD_NUMBER: _ClassVar[int]
    id: str
    label: str
    prov_type: str
    parent_id: str
    source_document: str
    source_location: str
    source_quote: str
    confidence: float
    checksum: str
    def __init__(self, id: _Optional[str] = ..., label: _Optional[str] = ..., prov_type: _Optional[str] = ..., parent_id: _Optional[str] = ..., source_document: _Optional[str] = ..., source_location: _Optional[str] = ..., source_quote: _Optional[str] = ..., confidence: _Optional[float] = ..., checksum: _Optional[str] = ...) -> None: ...

class ProvenanceEdge(_message.Message):
    __slots__ = ("id", "source", "target", "label", "direction")
    ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    DIRECTION_FIELD_NUMBER: _ClassVar[int]
    id: str
    source: str
    target: str
    label: str
    direction: str
    def __init__(self, id: _Optional[str] = ..., source: _Optional[str] = ..., target: _Optional[str] = ..., label: _Optional[str] = ..., direction: _Optional[str] = ...) -> None: ...

class ProvenanceResponse(_message.Message):
    __slots__ = ("nodes", "edges", "source")
    NODES_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    nodes: _containers.RepeatedCompositeFieldContainer[ProvenanceNode]
    edges: _containers.RepeatedCompositeFieldContainer[ProvenanceEdge]
    source: str
    def __init__(self, nodes: _Optional[_Iterable[_Union[ProvenanceNode, _Mapping]]] = ..., edges: _Optional[_Iterable[_Union[ProvenanceEdge, _Mapping]]] = ..., source: _Optional[str] = ...) -> None: ...

class ExportReportRequest(_message.Message):
    __slots__ = ("node_id", "format")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    format: ProvenanceReportFormat
    def __init__(self, node_id: _Optional[str] = ..., format: _Optional[_Union[ProvenanceReportFormat, str]] = ...) -> None: ...
