from __future__ import annotations
from typing import Optional
from node import Node

def list_reverse(first: Optional[Node]) -> Optional[Node]:
    """Reverses a singly-linked list in place with explicit type hints."""
    prev = None
    current = first
 
    while current is not None:
        next_node = current.next  # save next
        current.next = prev       # reverse the link
        prev = current            # move prev forward
        current = next_node       # move current forward
 
    return prev  # prev is the new head
