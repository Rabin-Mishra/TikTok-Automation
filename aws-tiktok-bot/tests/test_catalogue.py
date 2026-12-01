from collections import Counter

import config
from services.aws_services_list import AWS_SERVICES

REQUIRED = {"id", "name", "full_name", "category", "difficulty", "description",
            "use_cases", "related_services"}
CATEGORIES = {"Compute", "Storage", "Database", "Networking", "Security", "ML/AI",
              "Analytics", "DevOps", "Serverless", "Containers", "IoT", "Migration",
              "Cost Management", "Management"}


def test_catalogue_size_matches_series_length():
    assert len(AWS_SERVICES) >= 365
    assert config.SERIES_LENGTH == len(AWS_SERVICES)


def test_every_entry_has_required_keys_and_valid_values():
    for s in AWS_SERVICES:
        assert REQUIRED <= set(s), s.get("name")
        assert s["category"] in CATEGORIES, s["name"]
        assert s["difficulty"] in {"beginner", "intermediate", "advanced"}, s["name"]
        assert len(s["use_cases"]) == 3, s["name"]
        assert len(s["related_services"]) == 3, s["name"]


def test_names_are_unique_and_ids_sequential():
    # The tracker identifies completed services by name.
    names = Counter(s["name"] for s in AWS_SERVICES)
    assert [n for n, c in names.items() if c > 1] == []
    assert [s["id"] for s in AWS_SERVICES] == list(range(1, len(AWS_SERVICES) + 1))


def test_all_categories_present():
    assert {s["category"] for s in AWS_SERVICES} == CATEGORIES
