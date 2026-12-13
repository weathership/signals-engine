from . import types_pb2 as _types_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ExportFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EXPORT_FORMAT_UNSPECIFIED: _ClassVar[ExportFormat]
    EXPORT_FORMAT_JSON: _ClassVar[ExportFormat]
    EXPORT_FORMAT_CSV: _ClassVar[ExportFormat]
    EXPORT_FORMAT_GRAPHML: _ClassVar[ExportFormat]
    EXPORT_FORMAT_TURTLE: _ClassVar[ExportFormat]
    EXPORT_FORMAT_NTRIPLES: _ClassVar[ExportFormat]
    EXPORT_FORMAT_RDFXML: _ClassVar[ExportFormat]
    EXPORT_FORMAT_JSONLD: _ClassVar[ExportFormat]

class DistanceExportFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DISTANCE_EXPORT_FORMAT_UNSPECIFIED: _ClassVar[DistanceExportFormat]
    DISTANCE_EXPORT_FORMAT_CSV: _ClassVar[DistanceExportFormat]
    DISTANCE_EXPORT_FORMAT_JSONL: _ClassVar[DistanceExportFormat]
EXPORT_FORMAT_UNSPECIFIED: ExportFormat
EXPORT_FORMAT_JSON: ExportFormat
EXPORT_FORMAT_CSV: ExportFormat
EXPORT_FORMAT_GRAPHML: ExportFormat
EXPORT_FORMAT_TURTLE: ExportFormat
EXPORT_FORMAT_NTRIPLES: ExportFormat
EXPORT_FORMAT_RDFXML: ExportFormat
EXPORT_FORMAT_JSONLD: ExportFormat
DISTANCE_EXPORT_FORMAT_UNSPECIFIED: DistanceExportFormat
DISTANCE_EXPORT_FORMAT_CSV: DistanceExportFormat
DISTANCE_EXPORT_FORMAT_JSONL: DistanceExportFormat

class TransferImportRequest(_message.Message):
    __slots__ = ("filename", "content")
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    filename: str
    content: bytes
    def __init__(self, filename: _Optional[str] = ..., content: _Optional[bytes] = ...) -> None: ...

class ImportResponse(_message.Message):
    __slots__ = ("status", "message", "nodes_added", "edges_added", "nodes_imported", "edges_imported")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    NODES_ADDED_FIELD_NUMBER: _ClassVar[int]
    EDGES_ADDED_FIELD_NUMBER: _ClassVar[int]
    NODES_IMPORTED_FIELD_NUMBER: _ClassVar[int]
    EDGES_IMPORTED_FIELD_NUMBER: _ClassVar[int]
    status: str
    message: str
    nodes_added: int
    edges_added: int
    nodes_imported: int
    edges_imported: int
    def __init__(self, status: _Optional[str] = ..., message: _Optional[str] = ..., nodes_added: _Optional[int] = ..., edges_added: _Optional[int] = ..., nodes_imported: _Optional[int] = ..., edges_imported: _Optional[int] = ...) -> None: ...

class ExportRequest(_message.Message):
    __slots__ = ("format", "node_ids")
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    NODE_IDS_FIELD_NUMBER: _ClassVar[int]
    format: ExportFormat
    node_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, format: _Optional[_Union[ExportFormat, str]] = ..., node_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ExportDistancesRequest(_message.Message):
    __slots__ = ("format", "node_subset", "include")
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    NODE_SUBSET_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_FIELD_NUMBER: _ClassVar[int]
    format: DistanceExportFormat
    node_subset: _containers.RepeatedScalarFieldContainer[str]
    include: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, format: _Optional[_Union[DistanceExportFormat, str]] = ..., node_subset: _Optional[_Iterable[str]] = ..., include: _Optional[_Iterable[str]] = ...) -> None: ...
