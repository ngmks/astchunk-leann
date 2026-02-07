"""
ASTChunk - AST-based code chunking library.

This package provides tools for intelligently chunking source code
while preserving syntactic structure and semantic boundaries.
"""

from .astchunk import ANCESTOR_NODE_TYPES, ASTChunk
from .astchunk_builder import LANGUAGE_MAP, ASTChunkBuilder, get_supported_languages
from .astnode import ASTNode
from .preprocessing import (
    ByteRange,
    IntRange,
    get_largest_node_in_brange,
    get_nodes_in_brange,
    get_nws_count,
    get_nws_count_direct,
    preprocess_nws_count,
)

__version__ = "0.1.0"

__all__ = [
    "ANCESTOR_NODE_TYPES",
    "LANGUAGE_MAP",
    "ASTChunk",
    "ASTChunkBuilder",
    "ASTNode",
    "ByteRange",
    "IntRange",
    "get_largest_node_in_brange",
    "get_nodes_in_brange",
    "get_nws_count",
    "get_nws_count_direct",
    "get_supported_languages",
    "preprocess_nws_count",
]
