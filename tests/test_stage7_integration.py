import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from rellune_importer.cli import main
from rellune_importer.persistence import SQLiteRepository


class Stage7IntegrationTests(unittest.TestCase):
    def test_cli_imports_both_synthetic_providers_and_rebuilds_search(self):
        chatgpt = [{
            "id": "chat-stage7",
            "title": "Synthetic launch",
            "mapping": {
                "root": {"message": None},
                "u": {"parent": "root", "message": {
                    "id": "m-u", "author": {"role": "user"},
                    "content": {"parts": ["prepare the release checklist"]},
                }},
            },
        }]
        grok = {"conversations": [{
            "conversation_id": "grok-stage7",
            "name": "Synthetic migration",
            "messages": [{"message_id": "m-g", "role": "assistant", "text": "migration is ready"}],
        }]}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            chatgpt_path = root / "chatgpt.json"
            grok_path = root / "grok.json"
            database = root / "archive.sqlite3"
            chatgpt_path.write_text(json.dumps(chatgpt), encoding="utf-8")
            grok_path.write_text(json.dumps(grok), encoding="utf-8")

            for provider, path in (("chatgpt", chatgpt_path), ("grok", grok_path)):
                output = StringIO()
                with redirect_stdout(output):
                    self.assertEqual(main(["--database", str(database), "import", provider, str(path)]), 0)
                self.assertEqual(json.loads(output.getvalue())["conversations_imported"], 1)

            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--database", str(database), "search", "migration"]), 0)
            hits = json.loads(output.getvalue())
            self.assertEqual(len(hits), 1)
            self.assertEqual(hits[0]["provider"], "grok")

            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--database", str(database), "rebuild"]), 0)
            self.assertEqual(json.loads(output.getvalue())["indexed_messages"], 2)

            repository = SQLiteRepository(database)
            self.assertEqual(repository.count_conversations(), 2)
            repository.close()


if __name__ == "__main__":
    unittest.main()
