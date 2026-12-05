import datetime
import importlib.util
import json
import pathlib
import unittest
from unittest import mock


SPEC = importlib.util.spec_from_file_location("collect_public", pathlib.Path(__file__).resolve().parents[1] / "scripts/collect_public.py")
COLLECTOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COLLECTOR)
PUBLIC = {"isPrivate": False, "nameWithOwner": "example/public-project"}
RESTRICTED = {"isPrivate": True, "nameWithOwner": "example/restricted-fixture"}


def page(nodes=None, more=False, cursor=None):
    return {"nodes": nodes or [], "pageInfo": {"hasNextPage": more, "endCursor": cursor}}


class PublicCollectionTests(unittest.TestCase):
    def test_calendar_excludes_nonpublic_records_and_preserves_real_counts(self):
        now = datetime.datetime(2026, 12, 5, 12, tzinfo=datetime.timezone.utc)
        contribution_date = "2026-12-01T10:00:00Z"

        def response(query, variables):
            collection = {name: page() for name in COLLECTOR.CONNECTIONS}
            collection["commitContributionsByRepository"] = []
            if variables["from"][:7] != "2026-12":
                return collection
            contribution = {"isRestricted": False, "occurredAt": contribution_date}
            collection["commitContributionsByRepository"] = [
                {"repository": PUBLIC, "contributions": page([dict(contribution, commitCount=7)])},
                {"repository": RESTRICTED, "contributions": page([dict(contribution, commitCount=99)])},
            ]
            collection["pullRequestContributions"] = page([
                dict(contribution, pullRequest={"repository": PUBLIC}),
                dict(contribution, pullRequest={"repository": RESTRICTED}),
                dict(contribution, isRestricted=True, pullRequest=None),
            ])
            collection["pullRequestReviewContributions"] = page([
                dict(contribution, repository=PUBLIC),
                dict(contribution, repository=RESTRICTED),
            ])
            collection["issueContributions"] = page([dict(contribution, issue={"repository": PUBLIC})])
            collection["repositoryContributions"] = page([dict(contribution, repository=PUBLIC)])
            return collection

        with mock.patch.object(COLLECTOR, "graphql", side_effect=response) as graphql:
            calendar = COLLECTOR.collect_calendar(now)
        self.assertEqual(graphql.call_count, 13)
        self.assertEqual(calendar["total"], 11)
        self.assertEqual(calendar["active_days"], 1)
        self.assertEqual(len(calendar["cells"]), 365)
        self.assertEqual(calendar["public_repositories"], ["example/public-project"])
        self.assertNotIn("restricted-fixture", json.dumps(calendar))
        target = next(cell for cell in calendar["cells"] if cell["date"] == "2026-12-01")
        self.assertEqual(target["count"], 11)
        self.assertEqual(target["categories"]["commits"], 7)

    def test_connection_pagination_is_consumed(self):
        now = datetime.datetime(2026, 12, 5, 12, tzinfo=datetime.timezone.utc)

        def response(query, variables):
            contribution = {"isRestricted": False, "occurredAt": "2026-12-01T10:00:00Z", "pullRequest": {"repository": PUBLIC}}
            if variables.get("after"):
                return {"pullRequestContributions": page([contribution])}
            collection = {name: page() for name in COLLECTOR.CONNECTIONS}
            collection["commitContributionsByRepository"] = []
            if variables["from"][:7] == "2026-12":
                collection["pullRequestContributions"] = page([contribution], True, "next-page")
            return collection

        with mock.patch.object(COLLECTOR, "graphql", side_effect=response):
            calendar = COLLECTOR.collect_calendar(now)
        self.assertEqual(calendar["total"], 2)

    def test_incomplete_commit_data_fails_closed(self):
        now = datetime.datetime(2026, 12, 5, 12, tzinfo=datetime.timezone.utc)
        incomplete = {"commitContributionsByRepository": [{"repository": PUBLIC, "contributions": page([], True)}]}
        with mock.patch.object(COLLECTOR, "graphql", return_value=incomplete):
            with self.assertRaisesRegex(RuntimeError, "truncated"):
                COLLECTOR.collect_calendar(now)

    def test_public_repository_filter_is_explicit(self):
        self.assertTrue(COLLECTOR.public_repository(PUBLIC))
        self.assertFalse(COLLECTOR.public_repository(RESTRICTED))
        self.assertFalse(COLLECTOR.public_repository(None))
        self.assertFalse(COLLECTOR.public_repository({"nameWithOwner": "example/unknown"}))


if __name__ == "__main__":
    unittest.main()
