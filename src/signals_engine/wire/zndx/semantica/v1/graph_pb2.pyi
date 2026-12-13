from google.protobuf import struct_pb2 as _struct_pb2
from . import types_pb2 as _types_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PathAlgorithm(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PATH_ALGORITHM_UNSPECIFIED: _ClassVar[PathAlgorithm]
    PATH_ALGORITHM_BFS: _ClassVar[PathAlgorithm]
    PATH_ALGORITHM_DIJKSTRA: _ClassVar[PathAlgorithm]

class SearchRank(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SEARCH_RANK_UNSPECIFIED: _ClassVar[SearchRank]
    SEARCH_RANK_RELEVANCE: _ClassVar[SearchRank]
    SEARCH_RANK_PROXIMITY: _ClassVar[SearchRank]
    SEARCH_RANK_HYBRID: _ClassVar[SearchRank]

class DistanceMetric(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DISTANCE_METRIC_UNSPECIFIED: _ClassVar[DistanceMetric]
    DISTANCE_METRIC_HOPS: _ClassVar[DistanceMetric]
    DISTANCE_METRIC_WEIGHTED: _ClassVar[DistanceMetric]
    DISTANCE_METRIC_SEMANTIC: _ClassVar[DistanceMetric]

class GraphWatchEvent(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GRAPH_WATCH_EVENT_UNSPECIFIED: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_ADD_NODE: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_UPDATE_NODE: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_REMOVE_NODE: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_DELETE_NODE: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_ADD_EDGE: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_UPDATE_EDGE: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_REMOVE_EDGE: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_DELETE_EDGE: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_RELOAD_GRAPH: _ClassVar[GraphWatchEvent]
    GRAPH_WATCH_EVENT_RESET_GRAPH: _ClassVar[GraphWatchEvent]
PATH_ALGORITHM_UNSPECIFIED: PathAlgorithm
PATH_ALGORITHM_BFS: PathAlgorithm
PATH_ALGORITHM_DIJKSTRA: PathAlgorithm
SEARCH_RANK_UNSPECIFIED: SearchRank
SEARCH_RANK_RELEVANCE: SearchRank
SEARCH_RANK_PROXIMITY: SearchRank
SEARCH_RANK_HYBRID: SearchRank
DISTANCE_METRIC_UNSPECIFIED: DistanceMetric
DISTANCE_METRIC_HOPS: DistanceMetric
DISTANCE_METRIC_WEIGHTED: DistanceMetric
DISTANCE_METRIC_SEMANTIC: DistanceMetric
GRAPH_WATCH_EVENT_UNSPECIFIED: GraphWatchEvent
GRAPH_WATCH_EVENT_ADD_NODE: GraphWatchEvent
GRAPH_WATCH_EVENT_UPDATE_NODE: GraphWatchEvent
GRAPH_WATCH_EVENT_REMOVE_NODE: GraphWatchEvent
GRAPH_WATCH_EVENT_DELETE_NODE: GraphWatchEvent
GRAPH_WATCH_EVENT_ADD_EDGE: GraphWatchEvent
GRAPH_WATCH_EVENT_UPDATE_EDGE: GraphWatchEvent
GRAPH_WATCH_EVENT_REMOVE_EDGE: GraphWatchEvent
GRAPH_WATCH_EVENT_DELETE_EDGE: GraphWatchEvent
GRAPH_WATCH_EVENT_RELOAD_GRAPH: GraphWatchEvent
GRAPH_WATCH_EVENT_RESET_GRAPH: GraphWatchEvent

class BoundingBox(_message.Message):
    __slots__ = ("min_x", "min_y", "max_x", "max_y")
    MIN_X_FIELD_NUMBER: _ClassVar[int]
    MIN_Y_FIELD_NUMBER: _ClassVar[int]
    MAX_X_FIELD_NUMBER: _ClassVar[int]
    MAX_Y_FIELD_NUMBER: _ClassVar[int]
    min_x: float
    min_y: float
    max_x: float
    max_y: float
    def __init__(self, min_x: _Optional[float] = ..., min_y: _Optional[float] = ..., max_x: _Optional[float] = ..., max_y: _Optional[float] = ...) -> None: ...

class ListNodesRequest(_message.Message):
    __slots__ = ("type", "search", "bbox", "skip", "limit", "cursor")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    SEARCH_FIELD_NUMBER: _ClassVar[int]
    BBOX_FIELD_NUMBER: _ClassVar[int]
    SKIP_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    type: str
    search: str
    bbox: BoundingBox
    skip: int
    limit: int
    cursor: str
    def __init__(self, type: _Optional[str] = ..., search: _Optional[str] = ..., bbox: _Optional[_Union[BoundingBox, _Mapping]] = ..., skip: _Optional[int] = ..., limit: _Optional[int] = ..., cursor: _Optional[str] = ...) -> None: ...

class ListNodesChunk(_message.Message):
    __slots__ = ("page_header", "total", "skip", "limit", "next_cursor", "has_more", "nodes")
    PAGE_HEADER_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    SKIP_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    NODES_FIELD_NUMBER: _ClassVar[int]
    page_header: bool
    total: int
    skip: int
    limit: int
    next_cursor: str
    has_more: bool
    nodes: _containers.RepeatedCompositeFieldContainer[_types_pb2.Node]
    def __init__(self, page_header: _Optional[bool] = ..., total: _Optional[int] = ..., skip: _Optional[int] = ..., limit: _Optional[int] = ..., next_cursor: _Optional[str] = ..., has_more: _Optional[bool] = ..., nodes: _Optional[_Iterable[_Union[_types_pb2.Node, _Mapping]]] = ...) -> None: ...

class GetNodeRequest(_message.Message):
    __slots__ = ("node_id",)
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    def __init__(self, node_id: _Optional[str] = ...) -> None: ...

class GetNeighborsRequest(_message.Message):
    __slots__ = ("node_id", "depth")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    depth: int
    def __init__(self, node_id: _Optional[str] = ..., depth: _Optional[int] = ...) -> None: ...

class Neighbor(_message.Message):
    __slots__ = ("id", "type", "content", "relationship", "weight", "hop")
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    RELATIONSHIP_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    HOP_FIELD_NUMBER: _ClassVar[int]
    id: str
    type: str
    content: str
    relationship: str
    weight: float
    hop: int
    def __init__(self, id: _Optional[str] = ..., type: _Optional[str] = ..., content: _Optional[str] = ..., relationship: _Optional[str] = ..., weight: _Optional[float] = ..., hop: _Optional[int] = ...) -> None: ...

class GetNeighborsResponse(_message.Message):
    __slots__ = ("neighbors",)
    NEIGHBORS_FIELD_NUMBER: _ClassVar[int]
    neighbors: _containers.RepeatedCompositeFieldContainer[Neighbor]
    def __init__(self, neighbors: _Optional[_Iterable[_Union[Neighbor, _Mapping]]] = ...) -> None: ...

class ListEdgesRequest(_message.Message):
    __slots__ = ("type", "source", "target", "skip", "limit", "cursor")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    SKIP_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    type: str
    source: str
    target: str
    skip: int
    limit: int
    cursor: str
    def __init__(self, type: _Optional[str] = ..., source: _Optional[str] = ..., target: _Optional[str] = ..., skip: _Optional[int] = ..., limit: _Optional[int] = ..., cursor: _Optional[str] = ...) -> None: ...

class ListEdgesResponse(_message.Message):
    __slots__ = ("edges", "total", "skip", "limit", "next_cursor", "has_more")
    EDGES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    SKIP_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    edges: _containers.RepeatedCompositeFieldContainer[_types_pb2.Edge]
    total: int
    skip: int
    limit: int
    next_cursor: str
    has_more: bool
    def __init__(self, edges: _Optional[_Iterable[_Union[_types_pb2.Edge, _Mapping]]] = ..., total: _Optional[int] = ..., skip: _Optional[int] = ..., limit: _Optional[int] = ..., next_cursor: _Optional[str] = ..., has_more: _Optional[bool] = ...) -> None: ...

class FindPathRequest(_message.Message):
    __slots__ = ("source", "target", "algorithm", "directed")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    DIRECTED_FIELD_NUMBER: _ClassVar[int]
    source: str
    target: str
    algorithm: PathAlgorithm
    directed: bool
    def __init__(self, source: _Optional[str] = ..., target: _Optional[str] = ..., algorithm: _Optional[_Union[PathAlgorithm, str]] = ..., directed: _Optional[bool] = ...) -> None: ...

class Path(_message.Message):
    __slots__ = ("source", "target", "algorithm", "path", "edge_ids", "total_weight", "directed", "hop_count", "distance_band", "semantic_similarity", "path_coherence_score", "confidence_decay", "bottleneck_node", "alternative_path_count", "interpretation")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    ALGORITHM_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    EDGE_IDS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    DIRECTED_FIELD_NUMBER: _ClassVar[int]
    HOP_COUNT_FIELD_NUMBER: _ClassVar[int]
    DISTANCE_BAND_FIELD_NUMBER: _ClassVar[int]
    SEMANTIC_SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    PATH_COHERENCE_SCORE_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_DECAY_FIELD_NUMBER: _ClassVar[int]
    BOTTLENECK_NODE_FIELD_NUMBER: _ClassVar[int]
    ALTERNATIVE_PATH_COUNT_FIELD_NUMBER: _ClassVar[int]
    INTERPRETATION_FIELD_NUMBER: _ClassVar[int]
    source: str
    target: str
    algorithm: PathAlgorithm
    path: _containers.RepeatedScalarFieldContainer[str]
    edge_ids: _containers.RepeatedScalarFieldContainer[str]
    total_weight: float
    directed: bool
    hop_count: int
    distance_band: str
    semantic_similarity: float
    path_coherence_score: float
    confidence_decay: float
    bottleneck_node: str
    alternative_path_count: int
    interpretation: str
    def __init__(self, source: _Optional[str] = ..., target: _Optional[str] = ..., algorithm: _Optional[_Union[PathAlgorithm, str]] = ..., path: _Optional[_Iterable[str]] = ..., edge_ids: _Optional[_Iterable[str]] = ..., total_weight: _Optional[float] = ..., directed: _Optional[bool] = ..., hop_count: _Optional[int] = ..., distance_band: _Optional[str] = ..., semantic_similarity: _Optional[float] = ..., path_coherence_score: _Optional[float] = ..., confidence_decay: _Optional[float] = ..., bottleneck_node: _Optional[str] = ..., alternative_path_count: _Optional[int] = ..., interpretation: _Optional[str] = ...) -> None: ...

class SearchNodesRequest(_message.Message):
    __slots__ = ("query", "limit", "node_type", "min_confidence", "tags", "anchor_node", "max_hops", "rank_by")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    NODE_TYPE_FIELD_NUMBER: _ClassVar[int]
    MIN_CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    ANCHOR_NODE_FIELD_NUMBER: _ClassVar[int]
    MAX_HOPS_FIELD_NUMBER: _ClassVar[int]
    RANK_BY_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    node_type: str
    min_confidence: float
    tags: _containers.RepeatedScalarFieldContainer[str]
    anchor_node: str
    max_hops: int
    rank_by: SearchRank
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ..., node_type: _Optional[str] = ..., min_confidence: _Optional[float] = ..., tags: _Optional[_Iterable[str]] = ..., anchor_node: _Optional[str] = ..., max_hops: _Optional[int] = ..., rank_by: _Optional[_Union[SearchRank, str]] = ...) -> None: ...

class SearchHit(_message.Message):
    __slots__ = ("node", "score", "hop_distance", "semantic_similarity")
    NODE_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    HOP_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    SEMANTIC_SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    node: _types_pb2.Node
    score: float
    hop_distance: int
    semantic_similarity: float
    def __init__(self, node: _Optional[_Union[_types_pb2.Node, _Mapping]] = ..., score: _Optional[float] = ..., hop_distance: _Optional[int] = ..., semantic_similarity: _Optional[float] = ...) -> None: ...

class SearchNodesResponse(_message.Message):
    __slots__ = ("results", "total", "query")
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[SearchHit]
    total: int
    query: str
    def __init__(self, results: _Optional[_Iterable[_Union[SearchHit, _Mapping]]] = ..., total: _Optional[int] = ..., query: _Optional[str] = ...) -> None: ...

class DistanceMatrixRequest(_message.Message):
    __slots__ = ("node_ids", "metric")
    NODE_IDS_FIELD_NUMBER: _ClassVar[int]
    METRIC_FIELD_NUMBER: _ClassVar[int]
    node_ids: _containers.RepeatedScalarFieldContainer[str]
    metric: DistanceMetric
    def __init__(self, node_ids: _Optional[_Iterable[str]] = ..., metric: _Optional[_Union[DistanceMetric, str]] = ...) -> None: ...

class DistanceRow(_message.Message):
    __slots__ = ("cells", "present")
    CELLS_FIELD_NUMBER: _ClassVar[int]
    PRESENT_FIELD_NUMBER: _ClassVar[int]
    cells: _containers.RepeatedScalarFieldContainer[float]
    present: _containers.RepeatedScalarFieldContainer[bool]
    def __init__(self, cells: _Optional[_Iterable[float]] = ..., present: _Optional[_Iterable[bool]] = ...) -> None: ...

class UnreachablePair(_message.Message):
    __slots__ = ("source", "target")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    source: str
    target: str
    def __init__(self, source: _Optional[str] = ..., target: _Optional[str] = ...) -> None: ...

class DistanceMatrixResponse(_message.Message):
    __slots__ = ("nodes", "metric", "matrix", "unreachable_pairs", "computation_time_ms")
    NODES_FIELD_NUMBER: _ClassVar[int]
    METRIC_FIELD_NUMBER: _ClassVar[int]
    MATRIX_FIELD_NUMBER: _ClassVar[int]
    UNREACHABLE_PAIRS_FIELD_NUMBER: _ClassVar[int]
    COMPUTATION_TIME_MS_FIELD_NUMBER: _ClassVar[int]
    nodes: _containers.RepeatedScalarFieldContainer[str]
    metric: DistanceMetric
    matrix: _containers.RepeatedCompositeFieldContainer[DistanceRow]
    unreachable_pairs: _containers.RepeatedCompositeFieldContainer[UnreachablePair]
    computation_time_ms: float
    def __init__(self, nodes: _Optional[_Iterable[str]] = ..., metric: _Optional[_Union[DistanceMetric, str]] = ..., matrix: _Optional[_Iterable[_Union[DistanceRow, _Mapping]]] = ..., unreachable_pairs: _Optional[_Iterable[_Union[UnreachablePair, _Mapping]]] = ..., computation_time_ms: _Optional[float] = ...) -> None: ...

class SemanticNeighborhoodRequest(_message.Message):
    __slots__ = ("node_id", "top_k", "min_similarity")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    TOP_K_FIELD_NUMBER: _ClassVar[int]
    MIN_SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    node_id: str
    top_k: int
    min_similarity: float
    def __init__(self, node_id: _Optional[str] = ..., top_k: _Optional[int] = ..., min_similarity: _Optional[float] = ...) -> None: ...

class SemanticNeighbor(_message.Message):
    __slots__ = ("id", "type", "content", "similarity", "hop_distance")
    ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    HOP_DISTANCE_FIELD_NUMBER: _ClassVar[int]
    id: str
    type: str
    content: str
    similarity: float
    hop_distance: int
    def __init__(self, id: _Optional[str] = ..., type: _Optional[str] = ..., content: _Optional[str] = ..., similarity: _Optional[float] = ..., hop_distance: _Optional[int] = ...) -> None: ...

class SemanticNeighborhoodResponse(_message.Message):
    __slots__ = ("anchor_node", "neighbors", "total")
    ANCHOR_NODE_FIELD_NUMBER: _ClassVar[int]
    NEIGHBORS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    anchor_node: str
    neighbors: _containers.RepeatedCompositeFieldContainer[SemanticNeighbor]
    total: int
    def __init__(self, anchor_node: _Optional[str] = ..., neighbors: _Optional[_Iterable[_Union[SemanticNeighbor, _Mapping]]] = ..., total: _Optional[int] = ...) -> None: ...

class StatsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GraphStats(_message.Message):
    __slots__ = ("node_count", "edge_count", "node_types", "edge_types", "density")
    class NodeTypesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    class EdgeTypesEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    NODE_COUNT_FIELD_NUMBER: _ClassVar[int]
    EDGE_COUNT_FIELD_NUMBER: _ClassVar[int]
    NODE_TYPES_FIELD_NUMBER: _ClassVar[int]
    EDGE_TYPES_FIELD_NUMBER: _ClassVar[int]
    DENSITY_FIELD_NUMBER: _ClassVar[int]
    node_count: int
    edge_count: int
    node_types: _containers.ScalarMap[str, int]
    edge_types: _containers.ScalarMap[str, int]
    density: float
    def __init__(self, node_count: _Optional[int] = ..., edge_count: _Optional[int] = ..., node_types: _Optional[_Mapping[str, int]] = ..., edge_types: _Optional[_Mapping[str, int]] = ..., density: _Optional[float] = ...) -> None: ...

class WatchRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class WatchEvent(_message.Message):
    __slots__ = ("connected", "heartbeat", "resync_required", "event_type", "entity_id", "node", "edge", "extra")
    CONNECTED_FIELD_NUMBER: _ClassVar[int]
    HEARTBEAT_FIELD_NUMBER: _ClassVar[int]
    RESYNC_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    EVENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    ENTITY_ID_FIELD_NUMBER: _ClassVar[int]
    NODE_FIELD_NUMBER: _ClassVar[int]
    EDGE_FIELD_NUMBER: _ClassVar[int]
    EXTRA_FIELD_NUMBER: _ClassVar[int]
    connected: bool
    heartbeat: bool
    resync_required: bool
    event_type: GraphWatchEvent
    entity_id: str
    node: _types_pb2.Node
    edge: _types_pb2.Edge
    extra: _struct_pb2.Struct
    def __init__(self, connected: _Optional[bool] = ..., heartbeat: _Optional[bool] = ..., resync_required: _Optional[bool] = ..., event_type: _Optional[_Union[GraphWatchEvent, str]] = ..., entity_id: _Optional[str] = ..., node: _Optional[_Union[_types_pb2.Node, _Mapping]] = ..., edge: _Optional[_Union[_types_pb2.Edge, _Mapping]] = ..., extra: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...
