from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MarkdownKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MARKDOWN_KIND_UNSPECIFIED: _ClassVar[MarkdownKind]
    MARKDOWN_KIND_CONTEXT_NODE: _ClassVar[MarkdownKind]
    MARKDOWN_KIND_AGENT_MEMORY: _ClassVar[MarkdownKind]
MARKDOWN_KIND_UNSPECIFIED: MarkdownKind
MARKDOWN_KIND_CONTEXT_NODE: MarkdownKind
MARKDOWN_KIND_AGENT_MEMORY: MarkdownKind

class MarkdownResource(_message.Message):
    __slots__ = ("kind", "id")
    KIND_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    kind: MarkdownKind
    id: str
    def __init__(self, kind: _Optional[_Union[MarkdownKind, str]] = ..., id: _Optional[str] = ...) -> None: ...

class ReadMarkdownRequest(_message.Message):
    __slots__ = ("kind", "resource_id")
    KIND_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    kind: MarkdownKind
    resource_id: str
    def __init__(self, kind: _Optional[_Union[MarkdownKind, str]] = ..., resource_id: _Optional[str] = ...) -> None: ...

class ApplyMarkdownRequest(_message.Message):
    __slots__ = ("kind", "resource_id", "markdown", "expected_revision")
    KIND_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_REVISION_FIELD_NUMBER: _ClassVar[int]
    kind: MarkdownKind
    resource_id: str
    markdown: str
    expected_revision: str
    def __init__(self, kind: _Optional[_Union[MarkdownKind, str]] = ..., resource_id: _Optional[str] = ..., markdown: _Optional[str] = ..., expected_revision: _Optional[str] = ...) -> None: ...

class MarkdownDocument(_message.Message):
    __slots__ = ("resource", "source", "body", "revision", "editable", "changed")
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    EDITABLE_FIELD_NUMBER: _ClassVar[int]
    CHANGED_FIELD_NUMBER: _ClassVar[int]
    resource: MarkdownResource
    source: str
    body: str
    revision: str
    editable: bool
    changed: bool
    def __init__(self, resource: _Optional[_Union[MarkdownResource, _Mapping]] = ..., source: _Optional[str] = ..., body: _Optional[str] = ..., revision: _Optional[str] = ..., editable: _Optional[bool] = ..., changed: _Optional[bool] = ...) -> None: ...
