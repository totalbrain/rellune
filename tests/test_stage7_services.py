import json
import tempfile
import unittest
from pathlib import Path

from rellune_importer import ImportPipeline, OrganizationService, SQLiteRepository, SearchService, export_json


class Stage7ServiceTests(unittest.TestCase):
    def test_organization_filters_search_and_export_is_deterministic(self):
        document = {"conversations": [{
            "conversation_id": "org-1", "name": "Project planning",
            "messages": [{"message_id": "m-1", "role": "user", "text": "private launch notes"}],
        }]}
        with tempfile.TemporaryDirectory() as directory:
            repository = SQLiteRepository(Path(directory) / "archive.sqlite3")
            ImportPipeline(repository=repository).import_document("grok", document)
            conversation_id = repository.load_archive().conversations[0].local_id
            organization = OrganizationService(repository)
            project_id = organization.create_project("Launch")
            tag_id = organization.create_tag("private")
            organization.organize(conversation_id, project_ids=[project_id], tag_ids=[tag_id])
            service = SearchService(repository)
            self.assertEqual(len(service.search("notes", project="Launch", tag="private")), 1)
            first = export_json(repository)
            second = export_json(repository)
            self.assertEqual(first, second)
            payload = json.loads(first)
            self.assertEqual(payload["archive_format_version"], "1.0")
            self.assertEqual(len(payload["conversations"]), 1)
            repository.close()

    def test_delete_removes_canonical_and_projection_and_backup_reopens(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repository = SQLiteRepository(root / "archive.sqlite3")
            ImportPipeline(repository=repository).import_document("grok", {"conversations": [{
                "conversation_id": "delete-1", "messages": [{"role": "user", "text": "erase me"}],
            }]})
            conversation_id = repository.load_archive().conversations[0].local_id
            report = repository.delete_data(conversation_id=conversation_id)
            self.assertEqual(report["conversations_deleted"], 1)
            self.assertEqual(repository.count_conversations(), 0)
            self.assertEqual(SearchService(repository).search("erase"), [])
            backup = root / "backup.sqlite3"
            repository.backup(backup)
            repository.close()
            restored = SQLiteRepository(backup)
            self.assertEqual(restored.count_conversations(), 0)
            restored.close()


if __name__ == "__main__":
    unittest.main()
