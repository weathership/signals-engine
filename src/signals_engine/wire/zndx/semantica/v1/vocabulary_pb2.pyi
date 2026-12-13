from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ListSchemesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class VocabularyScheme(_message.Message):
    __slots__ = ("uri", "label", "description")
    URI_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    uri: str
    label: str
    description: str
    def __init__(self, uri: _Optional[str] = ..., label: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class ListSchemesResponse(_message.Message):
    __slots__ = ("schemes",)
    SCHEMES_FIELD_NUMBER: _ClassVar[int]
    schemes: _containers.RepeatedCompositeFieldContainer[VocabularyScheme]
    def __init__(self, schemes: _Optional[_Iterable[_Union[VocabularyScheme, _Mapping]]] = ...) -> None: ...

class ListConceptsRequest(_message.Message):
    __slots__ = ("scheme", "search")
    SCHEME_FIELD_NUMBER: _ClassVar[int]
    SEARCH_FIELD_NUMBER: _ClassVar[int]
    scheme: str
    search: str
    def __init__(self, scheme: _Optional[str] = ..., search: _Optional[str] = ...) -> None: ...

class Concept(_message.Message):
    __slots__ = ("uri", "pref_label", "alt_labels", "description", "notation", "scheme_uri", "parent_uri")
    URI_FIELD_NUMBER: _ClassVar[int]
    PREF_LABEL_FIELD_NUMBER: _ClassVar[int]
    ALT_LABELS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    NOTATION_FIELD_NUMBER: _ClassVar[int]
    SCHEME_URI_FIELD_NUMBER: _ClassVar[int]
    PARENT_URI_FIELD_NUMBER: _ClassVar[int]
    uri: str
    pref_label: str
    alt_labels: _containers.RepeatedScalarFieldContainer[str]
    description: str
    notation: str
    scheme_uri: str
    parent_uri: str
    def __init__(self, uri: _Optional[str] = ..., pref_label: _Optional[str] = ..., alt_labels: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., notation: _Optional[str] = ..., scheme_uri: _Optional[str] = ..., parent_uri: _Optional[str] = ...) -> None: ...

class ListConceptsResponse(_message.Message):
    __slots__ = ("concepts",)
    CONCEPTS_FIELD_NUMBER: _ClassVar[int]
    concepts: _containers.RepeatedCompositeFieldContainer[Concept]
    def __init__(self, concepts: _Optional[_Iterable[_Union[Concept, _Mapping]]] = ...) -> None: ...

class GetHierarchyRequest(_message.Message):
    __slots__ = ("scheme",)
    SCHEME_FIELD_NUMBER: _ClassVar[int]
    scheme: str
    def __init__(self, scheme: _Optional[str] = ...) -> None: ...

class ConceptNode(_message.Message):
    __slots__ = ("uri", "pref_label", "alt_labels", "description", "notation", "scheme_uri", "parent_uri", "children")
    URI_FIELD_NUMBER: _ClassVar[int]
    PREF_LABEL_FIELD_NUMBER: _ClassVar[int]
    ALT_LABELS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    NOTATION_FIELD_NUMBER: _ClassVar[int]
    SCHEME_URI_FIELD_NUMBER: _ClassVar[int]
    PARENT_URI_FIELD_NUMBER: _ClassVar[int]
    CHILDREN_FIELD_NUMBER: _ClassVar[int]
    uri: str
    pref_label: str
    alt_labels: _containers.RepeatedScalarFieldContainer[str]
    description: str
    notation: str
    scheme_uri: str
    parent_uri: str
    children: _containers.RepeatedCompositeFieldContainer[ConceptNode]
    def __init__(self, uri: _Optional[str] = ..., pref_label: _Optional[str] = ..., alt_labels: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., notation: _Optional[str] = ..., scheme_uri: _Optional[str] = ..., parent_uri: _Optional[str] = ..., children: _Optional[_Iterable[_Union[ConceptNode, _Mapping]]] = ...) -> None: ...

class GetHierarchyResponse(_message.Message):
    __slots__ = ("nodes",)
    NODES_FIELD_NUMBER: _ClassVar[int]
    nodes: _containers.RepeatedCompositeFieldContainer[ConceptNode]
    def __init__(self, nodes: _Optional[_Iterable[_Union[ConceptNode, _Mapping]]] = ...) -> None: ...

class VocabularyImportRequest(_message.Message):
    __slots__ = ("filename", "format", "content")
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    filename: str
    format: str
    content: bytes
    def __init__(self, filename: _Optional[str] = ..., format: _Optional[str] = ..., content: _Optional[bytes] = ...) -> None: ...

class VocabularyImportResponse(_message.Message):
    __slots__ = ("status", "filename", "nodes_added", "edges_added", "format")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    NODES_ADDED_FIELD_NUMBER: _ClassVar[int]
    EDGES_ADDED_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    status: str
    filename: str
    nodes_added: int
    edges_added: int
    format: str
    def __init__(self, status: _Optional[str] = ..., filename: _Optional[str] = ..., nodes_added: _Optional[int] = ..., edges_added: _Optional[int] = ..., format: _Optional[str] = ...) -> None: ...
