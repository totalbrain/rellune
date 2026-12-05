import unittest

from rellune_importer import ImportPipeline


class ImportPipelineTests(unittest.TestCase):
    def test_chatgpt_mapping_is_normalized_and_preserves_unknown_role(self):
        document = [{
            "id": "chat-1",
            "title": "A sanitized chat",
            "create_time": "2026-01-01T10:00:00Z",
            "mapping": {
                "root": {"message": None},
                "u": {"parent": "root", "message": {"id": "m-u", "author": {"role": "user"}, "content": {"parts": ["hello"]}, "create_time": "2026-01-01T10:00:01Z"}},
                "x": {"parent": "u", "message": {"id": "m-x", "author": {"role": "model"}, "content": {"parts": ["reply"]}}},
            },
        }]
        pipeline = ImportPipeline()
        summary = pipeline.import_document("chatgpt", document)

        self.assertEqual(summary.status, "completed")
        self.assertEqual(summary.conversations_imported, 1)
        conversation = pipeline.archive.conversations[0]
        self.assertEqual([m.role for m in conversation.messages], ["user", "unknown"])
        self.assertEqual(conversation.messages[1].source_role, "model")
        self.assertTrue(any("unmapped message role" in warning for warning in summary.warnings))
        self.assertEqual(pipeline.validate(), [])

    def test_grok_repeat_import_is_idempotent(self):
        document = {"conversations": [{"conversation_id": "g-1", "name": "Grok chat", "messages": [{"message_id": "m-1", "role": "user", "text": "hi"}]}]}
        pipeline = ImportPipeline()

        first = pipeline.import_document("grok", document)
        second = pipeline.import_document("grok", document)

        self.assertEqual(first.conversations_imported, 1)
        self.assertEqual(second.conversations_imported, 0)
        self.assertEqual(second.conversations_duplicate, 1)
        self.assertEqual(len(pipeline.archive.conversations), 1)

    def test_archive_level_shape_error_is_reported(self):
        pipeline = ImportPipeline()
        summary = pipeline.import_document("chatgpt", {"not": "an array"})

        self.assertEqual(summary.status, "failed")
        self.assertTrue(summary.failures)
        self.assertEqual(len(pipeline.archive.conversations), 0)


if __name__ == "__main__":
    unittest.main()

