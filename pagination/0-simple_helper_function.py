#!/usr/bin/env python3
"""This module contains a helper function for pagination."""


def index_range(page: int, page_size: int) -> tuple[int, int]:
    """Return the start and end indexes for a given page."""
    end_index = page * page_size
    start_index = (page - 1) * page_size
    return (start_index, end_index)
