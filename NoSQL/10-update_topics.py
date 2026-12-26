#!/usr/bin/env python3
"""Module that updates the topics of a school document."""


def update_topics(mongo_collection, name, topics):
    """Change all topics of the school documents with the given name."""
    mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )
