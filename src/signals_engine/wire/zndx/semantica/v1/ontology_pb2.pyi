from google.protobuf import struct_pb2 as _struct_pb2
from . import types_pb2 as _types_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class OntologyStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ONTOLOGY_STATUS_UNSPECIFIED: _ClassVar[OntologyStatus]
    ONTOLOGY_STATUS_PUBLISHED: _ClassVar[OntologyStatus]
    ONTOLOGY_STATUS_DRAFT: _ClassVar[OntologyStatus]
    ONTOLOGY_STATUS_EXTERNAL: _ClassVar[OntologyStatus]

class OntologyCreateMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ONTOLOGY_CREATE_UNSPECIFIED: _ClassVar[OntologyCreateMode]
    ONTOLOGY_CREATE_SCRATCH: _ClassVar[OntologyCreateMode]
    ONTOLOGY_CREATE_DATA: _ClassVar[OntologyCreateMode]
    ONTOLOGY_CREATE_TEXT: _ClassVar[OntologyCreateMode]

class AlignmentRelation(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ALIGNMENT_RELATION_UNSPECIFIED: _ClassVar[AlignmentRelation]
    ALIGNMENT_RELATION_OWL_EQUIVALENT_CLASS: _ClassVar[AlignmentRelation]
    ALIGNMENT_RELATION_OWL_EQUIVALENT_PROPERTY: _ClassVar[AlignmentRelation]
    ALIGNMENT_RELATION_SKOS_EXACT_MATCH: _ClassVar[AlignmentRelation]
    ALIGNMENT_RELATION_SKOS_CLOSE_MATCH: _ClassVar[AlignmentRelation]
    ALIGNMENT_RELATION_SKOS_BROAD_MATCH: _ClassVar[AlignmentRelation]
    ALIGNMENT_RELATION_SKOS_NARROW_MATCH: _ClassVar[AlignmentRelation]
    ALIGNMENT_RELATION_SKOS_RELATED_MATCH: _ClassVar[AlignmentRelation]

class HealthStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HEALTH_STATUS_UNSPECIFIED: _ClassVar[HealthStatus]
    HEALTH_STATUS_OK: _ClassVar[HealthStatus]
    HEALTH_STATUS_WARNING: _ClassVar[HealthStatus]
    HEALTH_STATUS_CRITICAL: _ClassVar[HealthStatus]
    HEALTH_STATUS_UNAVAILABLE: _ClassVar[HealthStatus]

class HealthIssueSeverity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HEALTH_ISSUE_UNSPECIFIED: _ClassVar[HealthIssueSeverity]
    HEALTH_ISSUE_INFO: _ClassVar[HealthIssueSeverity]
    HEALTH_ISSUE_WARNING: _ClassVar[HealthIssueSeverity]
    HEALTH_ISSUE_CRITICAL: _ClassVar[HealthIssueSeverity]

class ShaclQuality(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SHACL_QUALITY_UNSPECIFIED: _ClassVar[ShaclQuality]
    SHACL_QUALITY_STANDARD: _ClassVar[ShaclQuality]
    SHACL_QUALITY_STRICT: _ClassVar[ShaclQuality]

class ShaclStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SHACL_STATUS_UNSPECIFIED: _ClassVar[ShaclStatus]
    SHACL_STATUS_SUCCESS: _ClassVar[ShaclStatus]
    SHACL_STATUS_UNAVAILABLE: _ClassVar[ShaclStatus]
    SHACL_STATUS_ERROR: _ClassVar[ShaclStatus]

class ProposalState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PROPOSAL_STATE_UNSPECIFIED: _ClassVar[ProposalState]
    PROPOSAL_STATE_DRAFT: _ClassVar[ProposalState]
    PROPOSAL_STATE_PROPOSED: _ClassVar[ProposalState]
    PROPOSAL_STATE_APPROVED: _ClassVar[ProposalState]
    PROPOSAL_STATE_PUBLISHED: _ClassVar[ProposalState]
    PROPOSAL_STATE_REJECTED: _ClassVar[ProposalState]

class VersionState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VERSION_STATE_UNSPECIFIED: _ClassVar[VersionState]
    VERSION_STATE_DRAFT: _ClassVar[VersionState]
    VERSION_STATE_PUBLISHED: _ClassVar[VersionState]
ONTOLOGY_STATUS_UNSPECIFIED: OntologyStatus
ONTOLOGY_STATUS_PUBLISHED: OntologyStatus
ONTOLOGY_STATUS_DRAFT: OntologyStatus
ONTOLOGY_STATUS_EXTERNAL: OntologyStatus
ONTOLOGY_CREATE_UNSPECIFIED: OntologyCreateMode
ONTOLOGY_CREATE_SCRATCH: OntologyCreateMode
ONTOLOGY_CREATE_DATA: OntologyCreateMode
ONTOLOGY_CREATE_TEXT: OntologyCreateMode
ALIGNMENT_RELATION_UNSPECIFIED: AlignmentRelation
ALIGNMENT_RELATION_OWL_EQUIVALENT_CLASS: AlignmentRelation
ALIGNMENT_RELATION_OWL_EQUIVALENT_PROPERTY: AlignmentRelation
ALIGNMENT_RELATION_SKOS_EXACT_MATCH: AlignmentRelation
ALIGNMENT_RELATION_SKOS_CLOSE_MATCH: AlignmentRelation
ALIGNMENT_RELATION_SKOS_BROAD_MATCH: AlignmentRelation
ALIGNMENT_RELATION_SKOS_NARROW_MATCH: AlignmentRelation
ALIGNMENT_RELATION_SKOS_RELATED_MATCH: AlignmentRelation
HEALTH_STATUS_UNSPECIFIED: HealthStatus
HEALTH_STATUS_OK: HealthStatus
HEALTH_STATUS_WARNING: HealthStatus
HEALTH_STATUS_CRITICAL: HealthStatus
HEALTH_STATUS_UNAVAILABLE: HealthStatus
HEALTH_ISSUE_UNSPECIFIED: HealthIssueSeverity
HEALTH_ISSUE_INFO: HealthIssueSeverity
HEALTH_ISSUE_WARNING: HealthIssueSeverity
HEALTH_ISSUE_CRITICAL: HealthIssueSeverity
SHACL_QUALITY_UNSPECIFIED: ShaclQuality
SHACL_QUALITY_STANDARD: ShaclQuality
SHACL_QUALITY_STRICT: ShaclQuality
SHACL_STATUS_UNSPECIFIED: ShaclStatus
SHACL_STATUS_SUCCESS: ShaclStatus
SHACL_STATUS_UNAVAILABLE: ShaclStatus
SHACL_STATUS_ERROR: ShaclStatus
PROPOSAL_STATE_UNSPECIFIED: ProposalState
PROPOSAL_STATE_DRAFT: ProposalState
PROPOSAL_STATE_PROPOSED: ProposalState
PROPOSAL_STATE_APPROVED: ProposalState
PROPOSAL_STATE_PUBLISHED: ProposalState
PROPOSAL_STATE_REJECTED: ProposalState
VERSION_STATE_UNSPECIFIED: VersionState
VERSION_STATE_DRAFT: VersionState
VERSION_STATE_PUBLISHED: VersionState

class ListRegistryRequest(_message.Message):
    __slots__ = ("q", "status", "format")
    Q_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    q: str
    status: OntologyStatus
    format: str
    def __init__(self, q: _Optional[str] = ..., status: _Optional[_Union[OntologyStatus, str]] = ..., format: _Optional[str] = ...) -> None: ...

class OntologyEntry(_message.Message):
    __slots__ = ("uri", "name", "description", "format", "status", "source_url", "version", "class_count", "concept_count", "property_count", "loaded_at", "enabled", "tags")
    URI_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_URL_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    CLASS_COUNT_FIELD_NUMBER: _ClassVar[int]
    CONCEPT_COUNT_FIELD_NUMBER: _ClassVar[int]
    PROPERTY_COUNT_FIELD_NUMBER: _ClassVar[int]
    LOADED_AT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    uri: str
    name: str
    description: str
    format: str
    status: OntologyStatus
    source_url: str
    version: str
    class_count: int
    concept_count: int
    property_count: int
    loaded_at: str
    enabled: bool
    tags: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, uri: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., format: _Optional[str] = ..., status: _Optional[_Union[OntologyStatus, str]] = ..., source_url: _Optional[str] = ..., version: _Optional[str] = ..., class_count: _Optional[int] = ..., concept_count: _Optional[int] = ..., property_count: _Optional[int] = ..., loaded_at: _Optional[str] = ..., enabled: _Optional[bool] = ..., tags: _Optional[_Iterable[str]] = ...) -> None: ...

class ListRegistryResponse(_message.Message):
    __slots__ = ("entries",)
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[OntologyEntry]
    def __init__(self, entries: _Optional[_Iterable[_Union[OntologyEntry, _Mapping]]] = ...) -> None: ...

class PreviewRequest(_message.Message):
    __slots__ = ("url", "format", "content")
    URL_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    url: str
    format: str
    content: bytes
    def __init__(self, url: _Optional[str] = ..., format: _Optional[str] = ..., content: _Optional[bytes] = ...) -> None: ...

class OntologyPreview(_message.Message):
    __slots__ = ("uri", "name", "description", "namespace", "version", "license", "format", "estimated_triples", "source_url")
    URI_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    NAMESPACE_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    LICENSE_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_TRIPLES_FIELD_NUMBER: _ClassVar[int]
    SOURCE_URL_FIELD_NUMBER: _ClassVar[int]
    uri: str
    name: str
    description: str
    namespace: str
    version: str
    license: str
    format: str
    estimated_triples: int
    source_url: str
    def __init__(self, uri: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., namespace: _Optional[str] = ..., version: _Optional[str] = ..., license: _Optional[str] = ..., format: _Optional[str] = ..., estimated_triples: _Optional[int] = ..., source_url: _Optional[str] = ...) -> None: ...

class LoadOntologyRequest(_message.Message):
    __slots__ = ("url", "format", "name", "description", "tags", "content")
    URL_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    url: str
    format: str
    name: str
    description: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    content: bytes
    def __init__(self, url: _Optional[str] = ..., format: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., content: _Optional[bytes] = ...) -> None: ...

class LoadResult(_message.Message):
    __slots__ = ("status", "uri", "name", "nodes_added", "edges_added", "format")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    URI_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    NODES_ADDED_FIELD_NUMBER: _ClassVar[int]
    EDGES_ADDED_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    status: str
    uri: str
    name: str
    nodes_added: int
    edges_added: int
    format: str
    def __init__(self, status: _Optional[str] = ..., uri: _Optional[str] = ..., name: _Optional[str] = ..., nodes_added: _Optional[int] = ..., edges_added: _Optional[int] = ..., format: _Optional[str] = ...) -> None: ...

class CreateOntologyRequest(_message.Message):
    __slots__ = ("mode", "namespace", "name", "description", "tags", "sample_data", "schema_text", "provider", "model")
    MODE_FIELD_NUMBER: _ClassVar[int]
    NAMESPACE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    SAMPLE_DATA_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_TEXT_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    mode: OntologyCreateMode
    namespace: str
    name: str
    description: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    sample_data: str
    schema_text: str
    provider: str
    model: str
    def __init__(self, mode: _Optional[_Union[OntologyCreateMode, str]] = ..., namespace: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., sample_data: _Optional[str] = ..., schema_text: _Optional[str] = ..., provider: _Optional[str] = ..., model: _Optional[str] = ...) -> None: ...

class SearchOntologyRequest(_message.Message):
    __slots__ = ("q", "entity_type", "limit")
    Q_FIELD_NUMBER: _ClassVar[int]
    ENTITY_TYPE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    q: str
    entity_type: str
    limit: int
    def __init__(self, q: _Optional[str] = ..., entity_type: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class OntologySearchHit(_message.Message):
    __slots__ = ("uri", "label", "type", "entity_type", "definition", "source_ontology", "namespace_prefix")
    URI_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ENTITY_TYPE_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ONTOLOGY_FIELD_NUMBER: _ClassVar[int]
    NAMESPACE_PREFIX_FIELD_NUMBER: _ClassVar[int]
    uri: str
    label: str
    type: str
    entity_type: str
    definition: str
    source_ontology: str
    namespace_prefix: str
    def __init__(self, uri: _Optional[str] = ..., label: _Optional[str] = ..., type: _Optional[str] = ..., entity_type: _Optional[str] = ..., definition: _Optional[str] = ..., source_ontology: _Optional[str] = ..., namespace_prefix: _Optional[str] = ...) -> None: ...

class SearchOntologyResponse(_message.Message):
    __slots__ = ("hits",)
    HITS_FIELD_NUMBER: _ClassVar[int]
    hits: _containers.RepeatedCompositeFieldContainer[OntologySearchHit]
    def __init__(self, hits: _Optional[_Iterable[_Union[OntologySearchHit, _Mapping]]] = ...) -> None: ...

class GetOntologyGraphRequest(_message.Message):
    __slots__ = ("uri",)
    URI_FIELD_NUMBER: _ClassVar[int]
    uri: str
    def __init__(self, uri: _Optional[str] = ...) -> None: ...

class OntologyGraphNode(_message.Message):
    __slots__ = ("node", "entity_type")
    NODE_FIELD_NUMBER: _ClassVar[int]
    ENTITY_TYPE_FIELD_NUMBER: _ClassVar[int]
    node: _types_pb2.Node
    entity_type: str
    def __init__(self, node: _Optional[_Union[_types_pb2.Node, _Mapping]] = ..., entity_type: _Optional[str] = ...) -> None: ...

class OntologyGraph(_message.Message):
    __slots__ = ("uri", "nodes", "edges")
    URI_FIELD_NUMBER: _ClassVar[int]
    NODES_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    uri: str
    nodes: _containers.RepeatedCompositeFieldContainer[OntologyGraphNode]
    edges: _containers.RepeatedCompositeFieldContainer[_types_pb2.Edge]
    def __init__(self, uri: _Optional[str] = ..., nodes: _Optional[_Iterable[_Union[OntologyGraphNode, _Mapping]]] = ..., edges: _Optional[_Iterable[_Union[_types_pb2.Edge, _Mapping]]] = ...) -> None: ...

class GetEntityRequest(_message.Message):
    __slots__ = ("entity_uri",)
    ENTITY_URI_FIELD_NUMBER: _ClassVar[int]
    entity_uri: str
    def __init__(self, entity_uri: _Optional[str] = ...) -> None: ...

class EntityDetail(_message.Message):
    __slots__ = ("uri", "label", "type", "entity_type", "definition", "source_ontology", "owning_ontology", "superclasses", "subclasses", "domain", "range", "instance_count", "properties")
    URI_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ENTITY_TYPE_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ONTOLOGY_FIELD_NUMBER: _ClassVar[int]
    OWNING_ONTOLOGY_FIELD_NUMBER: _ClassVar[int]
    SUPERCLASSES_FIELD_NUMBER: _ClassVar[int]
    SUBCLASSES_FIELD_NUMBER: _ClassVar[int]
    DOMAIN_FIELD_NUMBER: _ClassVar[int]
    RANGE_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_COUNT_FIELD_NUMBER: _ClassVar[int]
    PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    uri: str
    label: str
    type: str
    entity_type: str
    definition: str
    source_ontology: str
    owning_ontology: str
    superclasses: _containers.RepeatedScalarFieldContainer[str]
    subclasses: _containers.RepeatedScalarFieldContainer[str]
    domain: _containers.RepeatedScalarFieldContainer[str]
    range: _containers.RepeatedScalarFieldContainer[str]
    instance_count: int
    properties: _struct_pb2.Struct
    def __init__(self, uri: _Optional[str] = ..., label: _Optional[str] = ..., type: _Optional[str] = ..., entity_type: _Optional[str] = ..., definition: _Optional[str] = ..., source_ontology: _Optional[str] = ..., owning_ontology: _Optional[str] = ..., superclasses: _Optional[_Iterable[str]] = ..., subclasses: _Optional[_Iterable[str]] = ..., domain: _Optional[_Iterable[str]] = ..., range: _Optional[_Iterable[str]] = ..., instance_count: _Optional[int] = ..., properties: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

class ListSkosSchemesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SkosScheme(_message.Message):
    __slots__ = ("uri", "title", "description", "concept_count")
    URI_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CONCEPT_COUNT_FIELD_NUMBER: _ClassVar[int]
    uri: str
    title: str
    description: str
    concept_count: int
    def __init__(self, uri: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., concept_count: _Optional[int] = ...) -> None: ...

class ListSkosSchemesResponse(_message.Message):
    __slots__ = ("schemes",)
    SCHEMES_FIELD_NUMBER: _ClassVar[int]
    schemes: _containers.RepeatedCompositeFieldContainer[SkosScheme]
    def __init__(self, schemes: _Optional[_Iterable[_Union[SkosScheme, _Mapping]]] = ...) -> None: ...

class SearchSkosRequest(_message.Message):
    __slots__ = ("query", "scheme_uri")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    SCHEME_URI_FIELD_NUMBER: _ClassVar[int]
    query: str
    scheme_uri: str
    def __init__(self, query: _Optional[str] = ..., scheme_uri: _Optional[str] = ...) -> None: ...

class GetSkosConceptRequest(_message.Message):
    __slots__ = ("concept_uri",)
    CONCEPT_URI_FIELD_NUMBER: _ClassVar[int]
    concept_uri: str
    def __init__(self, concept_uri: _Optional[str] = ...) -> None: ...

class SkosConcept(_message.Message):
    __slots__ = ("uri", "pref_label", "alt_labels", "hidden_labels", "definition", "scope_note", "editorial_note", "broader", "narrower", "related", "exact_match", "close_match", "broad_match", "narrow_match", "scheme_uri")
    URI_FIELD_NUMBER: _ClassVar[int]
    PREF_LABEL_FIELD_NUMBER: _ClassVar[int]
    ALT_LABELS_FIELD_NUMBER: _ClassVar[int]
    HIDDEN_LABELS_FIELD_NUMBER: _ClassVar[int]
    DEFINITION_FIELD_NUMBER: _ClassVar[int]
    SCOPE_NOTE_FIELD_NUMBER: _ClassVar[int]
    EDITORIAL_NOTE_FIELD_NUMBER: _ClassVar[int]
    BROADER_FIELD_NUMBER: _ClassVar[int]
    NARROWER_FIELD_NUMBER: _ClassVar[int]
    RELATED_FIELD_NUMBER: _ClassVar[int]
    EXACT_MATCH_FIELD_NUMBER: _ClassVar[int]
    CLOSE_MATCH_FIELD_NUMBER: _ClassVar[int]
    BROAD_MATCH_FIELD_NUMBER: _ClassVar[int]
    NARROW_MATCH_FIELD_NUMBER: _ClassVar[int]
    SCHEME_URI_FIELD_NUMBER: _ClassVar[int]
    uri: str
    pref_label: str
    alt_labels: _containers.RepeatedScalarFieldContainer[str]
    hidden_labels: _containers.RepeatedScalarFieldContainer[str]
    definition: str
    scope_note: str
    editorial_note: str
    broader: _containers.RepeatedScalarFieldContainer[str]
    narrower: _containers.RepeatedScalarFieldContainer[str]
    related: _containers.RepeatedScalarFieldContainer[str]
    exact_match: _containers.RepeatedScalarFieldContainer[str]
    close_match: _containers.RepeatedScalarFieldContainer[str]
    broad_match: _containers.RepeatedScalarFieldContainer[str]
    narrow_match: _containers.RepeatedScalarFieldContainer[str]
    scheme_uri: str
    def __init__(self, uri: _Optional[str] = ..., pref_label: _Optional[str] = ..., alt_labels: _Optional[_Iterable[str]] = ..., hidden_labels: _Optional[_Iterable[str]] = ..., definition: _Optional[str] = ..., scope_note: _Optional[str] = ..., editorial_note: _Optional[str] = ..., broader: _Optional[_Iterable[str]] = ..., narrower: _Optional[_Iterable[str]] = ..., related: _Optional[_Iterable[str]] = ..., exact_match: _Optional[_Iterable[str]] = ..., close_match: _Optional[_Iterable[str]] = ..., broad_match: _Optional[_Iterable[str]] = ..., narrow_match: _Optional[_Iterable[str]] = ..., scheme_uri: _Optional[str] = ...) -> None: ...

class ListAlignmentsRequest(_message.Message):
    __slots__ = ("uri",)
    URI_FIELD_NUMBER: _ClassVar[int]
    uri: str
    def __init__(self, uri: _Optional[str] = ...) -> None: ...

class OntologyAlignment(_message.Message):
    __slots__ = ("id", "source_uri", "source_label", "target_uri", "target_label", "relation", "predicate_uri", "confidence", "provenance", "source", "reviewer", "created_at", "updated_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_URI_FIELD_NUMBER: _ClassVar[int]
    SOURCE_LABEL_FIELD_NUMBER: _ClassVar[int]
    TARGET_URI_FIELD_NUMBER: _ClassVar[int]
    TARGET_LABEL_FIELD_NUMBER: _ClassVar[int]
    RELATION_FIELD_NUMBER: _ClassVar[int]
    PREDICATE_URI_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    PROVENANCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    REVIEWER_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    source_uri: str
    source_label: str
    target_uri: str
    target_label: str
    relation: AlignmentRelation
    predicate_uri: str
    confidence: float
    provenance: str
    source: str
    reviewer: str
    created_at: str
    updated_at: str
    def __init__(self, id: _Optional[str] = ..., source_uri: _Optional[str] = ..., source_label: _Optional[str] = ..., target_uri: _Optional[str] = ..., target_label: _Optional[str] = ..., relation: _Optional[_Union[AlignmentRelation, str]] = ..., predicate_uri: _Optional[str] = ..., confidence: _Optional[float] = ..., provenance: _Optional[str] = ..., source: _Optional[str] = ..., reviewer: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ...) -> None: ...

class ListAlignmentsResponse(_message.Message):
    __slots__ = ("alignments",)
    ALIGNMENTS_FIELD_NUMBER: _ClassVar[int]
    alignments: _containers.RepeatedCompositeFieldContainer[OntologyAlignment]
    def __init__(self, alignments: _Optional[_Iterable[_Union[OntologyAlignment, _Mapping]]] = ...) -> None: ...

class UpsertAlignmentRequest(_message.Message):
    __slots__ = ("source_uri", "source_label", "target_uri", "target_label", "relation", "confidence", "provenance", "source", "reviewer")
    SOURCE_URI_FIELD_NUMBER: _ClassVar[int]
    SOURCE_LABEL_FIELD_NUMBER: _ClassVar[int]
    TARGET_URI_FIELD_NUMBER: _ClassVar[int]
    TARGET_LABEL_FIELD_NUMBER: _ClassVar[int]
    RELATION_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    PROVENANCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    REVIEWER_FIELD_NUMBER: _ClassVar[int]
    source_uri: str
    source_label: str
    target_uri: str
    target_label: str
    relation: AlignmentRelation
    confidence: float
    provenance: str
    source: str
    reviewer: str
    def __init__(self, source_uri: _Optional[str] = ..., source_label: _Optional[str] = ..., target_uri: _Optional[str] = ..., target_label: _Optional[str] = ..., relation: _Optional[_Union[AlignmentRelation, str]] = ..., confidence: _Optional[float] = ..., provenance: _Optional[str] = ..., source: _Optional[str] = ..., reviewer: _Optional[str] = ...) -> None: ...

class DeleteAlignmentRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class DeleteAlignmentResponse(_message.Message):
    __slots__ = ("status", "id")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    status: str
    id: str
    def __init__(self, status: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class SuggestAlignmentsRequest(_message.Message):
    __slots__ = ("source_ontology_uri", "target_ontology_uri", "threshold", "limit")
    SOURCE_ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    TARGET_ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    THRESHOLD_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    source_ontology_uri: str
    target_ontology_uri: str
    threshold: float
    limit: int
    def __init__(self, source_ontology_uri: _Optional[str] = ..., target_ontology_uri: _Optional[str] = ..., threshold: _Optional[float] = ..., limit: _Optional[int] = ...) -> None: ...

class AlignmentSuggestion(_message.Message):
    __slots__ = ("source_uri", "source_label", "target_uri", "target_label", "relation", "score", "label_similarity", "embedding_similarity", "reason")
    SOURCE_URI_FIELD_NUMBER: _ClassVar[int]
    SOURCE_LABEL_FIELD_NUMBER: _ClassVar[int]
    TARGET_URI_FIELD_NUMBER: _ClassVar[int]
    TARGET_LABEL_FIELD_NUMBER: _ClassVar[int]
    RELATION_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    LABEL_SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    EMBEDDING_SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    source_uri: str
    source_label: str
    target_uri: str
    target_label: str
    relation: AlignmentRelation
    score: float
    label_similarity: float
    embedding_similarity: float
    reason: str
    def __init__(self, source_uri: _Optional[str] = ..., source_label: _Optional[str] = ..., target_uri: _Optional[str] = ..., target_label: _Optional[str] = ..., relation: _Optional[_Union[AlignmentRelation, str]] = ..., score: _Optional[float] = ..., label_similarity: _Optional[float] = ..., embedding_similarity: _Optional[float] = ..., reason: _Optional[str] = ...) -> None: ...

class SuggestAlignmentsResponse(_message.Message):
    __slots__ = ("suggestions",)
    SUGGESTIONS_FIELD_NUMBER: _ClassVar[int]
    suggestions: _containers.RepeatedCompositeFieldContainer[AlignmentSuggestion]
    def __init__(self, suggestions: _Optional[_Iterable[_Union[AlignmentSuggestion, _Mapping]]] = ...) -> None: ...

class OntologyHealthRequest(_message.Message):
    __slots__ = ("uri",)
    URI_FIELD_NUMBER: _ClassVar[int]
    uri: str
    def __init__(self, uri: _Optional[str] = ...) -> None: ...

class HealthDimension(_message.Message):
    __slots__ = ("key", "label", "score", "status", "detail")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    score: float
    status: HealthStatus
    detail: str
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., score: _Optional[float] = ..., status: _Optional[_Union[HealthStatus, str]] = ..., detail: _Optional[str] = ...) -> None: ...

class HealthIssue(_message.Message):
    __slots__ = ("id", "severity", "category", "entity_uri", "entity_label", "message", "action")
    ID_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    ENTITY_URI_FIELD_NUMBER: _ClassVar[int]
    ENTITY_LABEL_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    id: str
    severity: HealthIssueSeverity
    category: str
    entity_uri: str
    entity_label: str
    message: str
    action: str
    def __init__(self, id: _Optional[str] = ..., severity: _Optional[_Union[HealthIssueSeverity, str]] = ..., category: _Optional[str] = ..., entity_uri: _Optional[str] = ..., entity_label: _Optional[str] = ..., message: _Optional[str] = ..., action: _Optional[str] = ...) -> None: ...

class OntologyHealth(_message.Message):
    __slots__ = ("uri", "name", "total_score", "dimensions", "issues", "generated_at")
    URI_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TOTAL_SCORE_FIELD_NUMBER: _ClassVar[int]
    DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
    ISSUES_FIELD_NUMBER: _ClassVar[int]
    GENERATED_AT_FIELD_NUMBER: _ClassVar[int]
    uri: str
    name: str
    total_score: float
    dimensions: _containers.RepeatedCompositeFieldContainer[HealthDimension]
    issues: _containers.RepeatedCompositeFieldContainer[HealthIssue]
    generated_at: str
    def __init__(self, uri: _Optional[str] = ..., name: _Optional[str] = ..., total_score: _Optional[float] = ..., dimensions: _Optional[_Iterable[_Union[HealthDimension, _Mapping]]] = ..., issues: _Optional[_Iterable[_Union[HealthIssue, _Mapping]]] = ..., generated_at: _Optional[str] = ...) -> None: ...

class GenerateShaclRequest(_message.Message):
    __slots__ = ("uri", "quality_tier")
    URI_FIELD_NUMBER: _ClassVar[int]
    QUALITY_TIER_FIELD_NUMBER: _ClassVar[int]
    uri: str
    quality_tier: ShaclQuality
    def __init__(self, uri: _Optional[str] = ..., quality_tier: _Optional[_Union[ShaclQuality, str]] = ...) -> None: ...

class ShaclGenerateResponse(_message.Message):
    __slots__ = ("uri", "shacl_turtle", "shape_count", "generated_at")
    URI_FIELD_NUMBER: _ClassVar[int]
    SHACL_TURTLE_FIELD_NUMBER: _ClassVar[int]
    SHAPE_COUNT_FIELD_NUMBER: _ClassVar[int]
    GENERATED_AT_FIELD_NUMBER: _ClassVar[int]
    uri: str
    shacl_turtle: str
    shape_count: int
    generated_at: str
    def __init__(self, uri: _Optional[str] = ..., shacl_turtle: _Optional[str] = ..., shape_count: _Optional[int] = ..., generated_at: _Optional[str] = ...) -> None: ...

class ListShaclShapesRequest(_message.Message):
    __slots__ = ("uri",)
    URI_FIELD_NUMBER: _ClassVar[int]
    uri: str
    def __init__(self, uri: _Optional[str] = ...) -> None: ...

class ShaclShape(_message.Message):
    __slots__ = ("id", "target_class", "constraint_count", "constraints", "violation_count")
    ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_CLASS_FIELD_NUMBER: _ClassVar[int]
    CONSTRAINT_COUNT_FIELD_NUMBER: _ClassVar[int]
    CONSTRAINTS_FIELD_NUMBER: _ClassVar[int]
    VIOLATION_COUNT_FIELD_NUMBER: _ClassVar[int]
    id: str
    target_class: str
    constraint_count: int
    constraints: _containers.RepeatedScalarFieldContainer[str]
    violation_count: int
    def __init__(self, id: _Optional[str] = ..., target_class: _Optional[str] = ..., constraint_count: _Optional[int] = ..., constraints: _Optional[_Iterable[str]] = ..., violation_count: _Optional[int] = ...) -> None: ...

class ShaclShapesResponse(_message.Message):
    __slots__ = ("uri", "shapes", "shacl_turtle", "generated_at")
    URI_FIELD_NUMBER: _ClassVar[int]
    SHAPES_FIELD_NUMBER: _ClassVar[int]
    SHACL_TURTLE_FIELD_NUMBER: _ClassVar[int]
    GENERATED_AT_FIELD_NUMBER: _ClassVar[int]
    uri: str
    shapes: _containers.RepeatedCompositeFieldContainer[ShaclShape]
    shacl_turtle: str
    generated_at: str
    def __init__(self, uri: _Optional[str] = ..., shapes: _Optional[_Iterable[_Union[ShaclShape, _Mapping]]] = ..., shacl_turtle: _Optional[str] = ..., generated_at: _Optional[str] = ...) -> None: ...

class ValidateShaclRequest(_message.Message):
    __slots__ = ("uri", "shacl_turtle")
    URI_FIELD_NUMBER: _ClassVar[int]
    SHACL_TURTLE_FIELD_NUMBER: _ClassVar[int]
    uri: str
    shacl_turtle: bytes
    def __init__(self, uri: _Optional[str] = ..., shacl_turtle: _Optional[bytes] = ...) -> None: ...

class ShaclViolation(_message.Message):
    __slots__ = ("node", "path", "severity", "message", "focus_node", "source_shape")
    NODE_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    FOCUS_NODE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_SHAPE_FIELD_NUMBER: _ClassVar[int]
    node: str
    path: str
    severity: str
    message: str
    focus_node: str
    source_shape: str
    def __init__(self, node: _Optional[str] = ..., path: _Optional[str] = ..., severity: _Optional[str] = ..., message: _Optional[str] = ..., focus_node: _Optional[str] = ..., source_shape: _Optional[str] = ...) -> None: ...

class ShaclValidationResponse(_message.Message):
    __slots__ = ("uri", "conforms", "status", "message", "violations", "report_text")
    URI_FIELD_NUMBER: _ClassVar[int]
    CONFORMS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    VIOLATIONS_FIELD_NUMBER: _ClassVar[int]
    REPORT_TEXT_FIELD_NUMBER: _ClassVar[int]
    uri: str
    conforms: bool
    status: ShaclStatus
    message: str
    violations: _containers.RepeatedCompositeFieldContainer[ShaclViolation]
    report_text: str
    def __init__(self, uri: _Optional[str] = ..., conforms: _Optional[bool] = ..., status: _Optional[_Union[ShaclStatus, str]] = ..., message: _Optional[str] = ..., violations: _Optional[_Iterable[_Union[ShaclViolation, _Mapping]]] = ..., report_text: _Optional[str] = ...) -> None: ...

class RemoveOntologyRequest(_message.Message):
    __slots__ = ("ontology_uri",)
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    ontology_uri: str
    def __init__(self, ontology_uri: _Optional[str] = ...) -> None: ...

class RemoveOntologyResponse(_message.Message):
    __slots__ = ("status", "uri")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    URI_FIELD_NUMBER: _ClassVar[int]
    status: str
    uri: str
    def __init__(self, status: _Optional[str] = ..., uri: _Optional[str] = ...) -> None: ...

class ToggleOntologyRequest(_message.Message):
    __slots__ = ("ontology_uri",)
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    ontology_uri: str
    def __init__(self, ontology_uri: _Optional[str] = ...) -> None: ...

class ToggleResponse(_message.Message):
    __slots__ = ("uri", "enabled")
    URI_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    uri: str
    enabled: bool
    def __init__(self, uri: _Optional[str] = ..., enabled: _Optional[bool] = ...) -> None: ...

class RefreshOntologyRequest(_message.Message):
    __slots__ = ("ontology_uri",)
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    ontology_uri: str
    def __init__(self, ontology_uri: _Optional[str] = ...) -> None: ...

class RefreshResult(_message.Message):
    __slots__ = ("status", "uri", "nodes_added", "edges_added")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    URI_FIELD_NUMBER: _ClassVar[int]
    NODES_ADDED_FIELD_NUMBER: _ClassVar[int]
    EDGES_ADDED_FIELD_NUMBER: _ClassVar[int]
    status: str
    uri: str
    nodes_added: int
    edges_added: int
    def __init__(self, status: _Optional[str] = ..., uri: _Optional[str] = ..., nodes_added: _Optional[int] = ..., edges_added: _Optional[int] = ...) -> None: ...

class DraftDiff(_message.Message):
    __slots__ = ("added_classes", "removed_classes", "modified_classes", "added_properties", "removed_properties", "modified_properties", "added_restrictions", "removed_restrictions", "added_axioms", "removed_axioms", "annotation_changes")
    ADDED_CLASSES_FIELD_NUMBER: _ClassVar[int]
    REMOVED_CLASSES_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_CLASSES_FIELD_NUMBER: _ClassVar[int]
    ADDED_PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    REMOVED_PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_PROPERTIES_FIELD_NUMBER: _ClassVar[int]
    ADDED_RESTRICTIONS_FIELD_NUMBER: _ClassVar[int]
    REMOVED_RESTRICTIONS_FIELD_NUMBER: _ClassVar[int]
    ADDED_AXIOMS_FIELD_NUMBER: _ClassVar[int]
    REMOVED_AXIOMS_FIELD_NUMBER: _ClassVar[int]
    ANNOTATION_CHANGES_FIELD_NUMBER: _ClassVar[int]
    added_classes: _containers.RepeatedScalarFieldContainer[str]
    removed_classes: _containers.RepeatedScalarFieldContainer[str]
    modified_classes: _struct_pb2.Struct
    added_properties: _containers.RepeatedScalarFieldContainer[str]
    removed_properties: _containers.RepeatedScalarFieldContainer[str]
    modified_properties: _struct_pb2.Struct
    added_restrictions: _containers.RepeatedCompositeFieldContainer[_struct_pb2.Struct]
    removed_restrictions: _containers.RepeatedCompositeFieldContainer[_struct_pb2.Struct]
    added_axioms: _containers.RepeatedCompositeFieldContainer[_struct_pb2.Struct]
    removed_axioms: _containers.RepeatedCompositeFieldContainer[_struct_pb2.Struct]
    annotation_changes: _struct_pb2.Struct
    def __init__(self, added_classes: _Optional[_Iterable[str]] = ..., removed_classes: _Optional[_Iterable[str]] = ..., modified_classes: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., added_properties: _Optional[_Iterable[str]] = ..., removed_properties: _Optional[_Iterable[str]] = ..., modified_properties: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., added_restrictions: _Optional[_Iterable[_Union[_struct_pb2.Struct, _Mapping]]] = ..., removed_restrictions: _Optional[_Iterable[_Union[_struct_pb2.Struct, _Mapping]]] = ..., added_axioms: _Optional[_Iterable[_Union[_struct_pb2.Struct, _Mapping]]] = ..., removed_axioms: _Optional[_Iterable[_Union[_struct_pb2.Struct, _Mapping]]] = ..., annotation_changes: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

class SaveDraftRequest(_message.Message):
    __slots__ = ("ontology_uri", "diff", "author", "summary", "timestamp")
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    DIFF_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    ontology_uri: str
    diff: DraftDiff
    author: str
    summary: str
    timestamp: str
    def __init__(self, ontology_uri: _Optional[str] = ..., diff: _Optional[_Union[DraftDiff, _Mapping]] = ..., author: _Optional[str] = ..., summary: _Optional[str] = ..., timestamp: _Optional[str] = ...) -> None: ...

class Draft(_message.Message):
    __slots__ = ("draft_id", "ontology_uri", "diff", "author", "summary", "created_at", "updated_at")
    DRAFT_ID_FIELD_NUMBER: _ClassVar[int]
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    DIFF_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    draft_id: str
    ontology_uri: str
    diff: DraftDiff
    author: str
    summary: str
    created_at: str
    updated_at: str
    def __init__(self, draft_id: _Optional[str] = ..., ontology_uri: _Optional[str] = ..., diff: _Optional[_Union[DraftDiff, _Mapping]] = ..., author: _Optional[str] = ..., summary: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ...) -> None: ...

class ListDraftsRequest(_message.Message):
    __slots__ = ("ontology_uri",)
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    ontology_uri: str
    def __init__(self, ontology_uri: _Optional[str] = ...) -> None: ...

class ListDraftsResponse(_message.Message):
    __slots__ = ("drafts",)
    DRAFTS_FIELD_NUMBER: _ClassVar[int]
    drafts: _containers.RepeatedCompositeFieldContainer[Draft]
    def __init__(self, drafts: _Optional[_Iterable[_Union[Draft, _Mapping]]] = ...) -> None: ...

class GetDraftRequest(_message.Message):
    __slots__ = ("draft_id",)
    DRAFT_ID_FIELD_NUMBER: _ClassVar[int]
    draft_id: str
    def __init__(self, draft_id: _Optional[str] = ...) -> None: ...

class ProposeRequest(_message.Message):
    __slots__ = ("draft_id", "ontology_uri", "summary", "reviewer")
    DRAFT_ID_FIELD_NUMBER: _ClassVar[int]
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    REVIEWER_FIELD_NUMBER: _ClassVar[int]
    draft_id: str
    ontology_uri: str
    summary: str
    reviewer: str
    def __init__(self, draft_id: _Optional[str] = ..., ontology_uri: _Optional[str] = ..., summary: _Optional[str] = ..., reviewer: _Optional[str] = ...) -> None: ...

class Comment(_message.Message):
    __slots__ = ("id", "element_uri", "text", "author", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_URI_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    element_uri: str
    text: str
    author: str
    created_at: str
    def __init__(self, id: _Optional[str] = ..., element_uri: _Optional[str] = ..., text: _Optional[str] = ..., author: _Optional[str] = ..., created_at: _Optional[str] = ...) -> None: ...

class Proposal(_message.Message):
    __slots__ = ("proposal_id", "draft_id", "ontology_uri", "summary", "author", "reviewer", "state", "impact_analysis", "shacl_validation", "created_at", "updated_at", "comments")
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    DRAFT_ID_FIELD_NUMBER: _ClassVar[int]
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    REVIEWER_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    IMPACT_ANALYSIS_FIELD_NUMBER: _ClassVar[int]
    SHACL_VALIDATION_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    proposal_id: str
    draft_id: str
    ontology_uri: str
    summary: str
    author: str
    reviewer: str
    state: ProposalState
    impact_analysis: _struct_pb2.Struct
    shacl_validation: _struct_pb2.Struct
    created_at: str
    updated_at: str
    comments: _containers.RepeatedCompositeFieldContainer[Comment]
    def __init__(self, proposal_id: _Optional[str] = ..., draft_id: _Optional[str] = ..., ontology_uri: _Optional[str] = ..., summary: _Optional[str] = ..., author: _Optional[str] = ..., reviewer: _Optional[str] = ..., state: _Optional[_Union[ProposalState, str]] = ..., impact_analysis: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., shacl_validation: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., comments: _Optional[_Iterable[_Union[Comment, _Mapping]]] = ...) -> None: ...

class ListProposalsRequest(_message.Message):
    __slots__ = ("ontology_uri", "state")
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    ontology_uri: str
    state: ProposalState
    def __init__(self, ontology_uri: _Optional[str] = ..., state: _Optional[_Union[ProposalState, str]] = ...) -> None: ...

class ListProposalsResponse(_message.Message):
    __slots__ = ("proposals",)
    PROPOSALS_FIELD_NUMBER: _ClassVar[int]
    proposals: _containers.RepeatedCompositeFieldContainer[Proposal]
    def __init__(self, proposals: _Optional[_Iterable[_Union[Proposal, _Mapping]]] = ...) -> None: ...

class GetProposalRequest(_message.Message):
    __slots__ = ("proposal_id",)
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    proposal_id: str
    def __init__(self, proposal_id: _Optional[str] = ...) -> None: ...

class ApproveProposalRequest(_message.Message):
    __slots__ = ("proposal_id",)
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    proposal_id: str
    def __init__(self, proposal_id: _Optional[str] = ...) -> None: ...

class ApproveProposalResponse(_message.Message):
    __slots__ = ("status", "proposal_id")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    status: str
    proposal_id: str
    def __init__(self, status: _Optional[str] = ..., proposal_id: _Optional[str] = ...) -> None: ...

class RejectProposalRequest(_message.Message):
    __slots__ = ("proposal_id",)
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    proposal_id: str
    def __init__(self, proposal_id: _Optional[str] = ...) -> None: ...

class RejectProposalResponse(_message.Message):
    __slots__ = ("status", "proposal_id")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    status: str
    proposal_id: str
    def __init__(self, status: _Optional[str] = ..., proposal_id: _Optional[str] = ...) -> None: ...

class PublishProposalRequest(_message.Message):
    __slots__ = ("proposal_id",)
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    proposal_id: str
    def __init__(self, proposal_id: _Optional[str] = ...) -> None: ...

class PublishProposalResponse(_message.Message):
    __slots__ = ("status", "proposal_id", "version", "nodes_added", "edges_added")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    NODES_ADDED_FIELD_NUMBER: _ClassVar[int]
    EDGES_ADDED_FIELD_NUMBER: _ClassVar[int]
    status: str
    proposal_id: str
    version: str
    nodes_added: int
    edges_added: int
    def __init__(self, status: _Optional[str] = ..., proposal_id: _Optional[str] = ..., version: _Optional[str] = ..., nodes_added: _Optional[int] = ..., edges_added: _Optional[int] = ...) -> None: ...

class CommentRequest(_message.Message):
    __slots__ = ("proposal_id", "element_uri", "text", "author")
    PROPOSAL_ID_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_URI_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    proposal_id: str
    element_uri: str
    text: str
    author: str
    def __init__(self, proposal_id: _Optional[str] = ..., element_uri: _Optional[str] = ..., text: _Optional[str] = ..., author: _Optional[str] = ...) -> None: ...

class CommentResponse(_message.Message):
    __slots__ = ("status", "comment_id")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    COMMENT_ID_FIELD_NUMBER: _ClassVar[int]
    status: str
    comment_id: str
    def __init__(self, status: _Optional[str] = ..., comment_id: _Optional[str] = ...) -> None: ...

class ListVersionsRequest(_message.Message):
    __slots__ = ("ontology_uri",)
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    ontology_uri: str
    def __init__(self, ontology_uri: _Optional[str] = ...) -> None: ...

class Version(_message.Message):
    __slots__ = ("version_id", "ontology_uri", "state", "author", "date", "diff_summary")
    VERSION_ID_FIELD_NUMBER: _ClassVar[int]
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    DIFF_SUMMARY_FIELD_NUMBER: _ClassVar[int]
    version_id: str
    ontology_uri: str
    state: VersionState
    author: str
    date: str
    diff_summary: _struct_pb2.Struct
    def __init__(self, version_id: _Optional[str] = ..., ontology_uri: _Optional[str] = ..., state: _Optional[_Union[VersionState, str]] = ..., author: _Optional[str] = ..., date: _Optional[str] = ..., diff_summary: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

class ListVersionsResponse(_message.Message):
    __slots__ = ("versions",)
    VERSIONS_FIELD_NUMBER: _ClassVar[int]
    versions: _containers.RepeatedCompositeFieldContainer[Version]
    def __init__(self, versions: _Optional[_Iterable[_Union[Version, _Mapping]]] = ...) -> None: ...

class CompareVersionsRequest(_message.Message):
    __slots__ = ("ontology_uri", "version1", "version2")
    ONTOLOGY_URI_FIELD_NUMBER: _ClassVar[int]
    VERSION1_FIELD_NUMBER: _ClassVar[int]
    VERSION2_FIELD_NUMBER: _ClassVar[int]
    ontology_uri: str
    version1: str
    version2: str
    def __init__(self, ontology_uri: _Optional[str] = ..., version1: _Optional[str] = ..., version2: _Optional[str] = ...) -> None: ...

class CompareVersionsResponse(_message.Message):
    __slots__ = ("version1", "version2", "metadata_changes", "class_changes", "property_changes", "restriction_changes", "axiom_changes")
    VERSION1_FIELD_NUMBER: _ClassVar[int]
    VERSION2_FIELD_NUMBER: _ClassVar[int]
    METADATA_CHANGES_FIELD_NUMBER: _ClassVar[int]
    CLASS_CHANGES_FIELD_NUMBER: _ClassVar[int]
    PROPERTY_CHANGES_FIELD_NUMBER: _ClassVar[int]
    RESTRICTION_CHANGES_FIELD_NUMBER: _ClassVar[int]
    AXIOM_CHANGES_FIELD_NUMBER: _ClassVar[int]
    version1: str
    version2: str
    metadata_changes: _struct_pb2.Struct
    class_changes: _struct_pb2.Struct
    property_changes: _struct_pb2.Struct
    restriction_changes: _struct_pb2.Struct
    axiom_changes: _struct_pb2.Struct
    def __init__(self, version1: _Optional[str] = ..., version2: _Optional[str] = ..., metadata_changes: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., class_changes: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., property_changes: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., restriction_changes: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., axiom_changes: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

class GetEntityAlignmentsRequest(_message.Message):
    __slots__ = ("entity_uri",)
    ENTITY_URI_FIELD_NUMBER: _ClassVar[int]
    entity_uri: str
    def __init__(self, entity_uri: _Optional[str] = ...) -> None: ...

class EntityAlignment(_message.Message):
    __slots__ = ("source", "predicate", "target")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    PREDICATE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    source: str
    predicate: str
    target: str
    def __init__(self, source: _Optional[str] = ..., predicate: _Optional[str] = ..., target: _Optional[str] = ...) -> None: ...

class GetEntityAlignmentsResponse(_message.Message):
    __slots__ = ("alignments",)
    ALIGNMENTS_FIELD_NUMBER: _ClassVar[int]
    alignments: _containers.RepeatedCompositeFieldContainer[EntityAlignment]
    def __init__(self, alignments: _Optional[_Iterable[_Union[EntityAlignment, _Mapping]]] = ...) -> None: ...
