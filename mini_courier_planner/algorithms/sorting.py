"""
Phase 2 - Parcel Sorting Module (Merge Sort)
Sorts parcels by delivery deadline (ascending) and priority (descending) as tie-breaker.
Uses a custom stable Merge Sort implementation (O(n log n) time, O(n) space).
"""

from typing import List, Dict, Any, Tuple


def _parcel_key(parcel: Dict[str, Any]) -> Tuple[int, int]:
    """Return sorting key: earlier deadline first, higher priority on ties."""
    return (parcel["deadline"], -parcel["priority"])


def _merge(left: List[Dict[str, Any]], right: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Merge two sorted parcel lists stably."""
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        # Using <= preserves stability when keys are equal
        if _parcel_key(left[i]) <= _parcel_key(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(parcels: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Divide-and-conquer Merge Sort on parcel list."""
    if len(parcels) <= 1:
        return list(parcels)

    mid = len(parcels) // 2
    left_sorted = merge_sort(parcels[:mid])
    right_sorted = merge_sort(parcels[mid:])
    return _merge(left_sorted, right_sorted)


def sort_parcels(parcels: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Sort parcels primarily by deadline (earlier first),
    secondarily by priority (higher first) using Merge Sort.
    """
    if not parcels:
        return []
    return merge_sort(parcels)


def print_sorted_parcels(parcels: List[Dict[str, Any]]) -> None:
    """Pretty-print sorted parcels for demonstration."""
    print("\n=== Sorted Parcels (Merge Sort: Deadline ↑, Priority ↓) ===")
    print(f"{'ID':<8} {'Weight':<8} {'Value':<8} {'Priority':<10} {'Deadline':<10} {'Destination'}")
    print("-" * 65)
    for p in parcels:
        print(f"{p['id']:<8} {p['weight']:<8} {p['value']:<8} "
              f"{p['priority']:<10} {p['deadline']:<10} {p['destination']}")
