"""Mutation tests for the audit of the published records."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from audit import audit


class Mutations(unittest.TestCase):
    def rejects(self, name, mutate):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            for filename in ["r41.txt", "r43.txt", "proofs.jsonl"]:
                data = (Path("results") / filename).read_text()
                if filename == name:
                    data = mutate(data)
                (root / filename).write_text(data)
            with (
                self.assertRaises((ValueError, StopIteration)),
                redirect_stdout(StringIO()),
            ):
                audit(root, Path("build"))

    def test_missing_proof(self):
        self.rejects("proofs.jsonl", lambda s: s.split("\n", 1)[1])

    def test_false_divisor(self):
        self.rejects("proofs.jsonl", lambda s: s.replace("[23,2]", "[23,3]", 1))

    def test_wrong_counter(self):
        self.rejects("r41.txt", lambda s: s.replace("158355", "158354", 1))

    def test_missing_trailer(self):
        self.rejects("r43.txt", lambda s: s.split("END ")[0])

    def test_checksum(self):
        self.rejects(
            "r43.txt",
            lambda s: s.replace("7289185430678089104", "7289185430678089103", 1),
        )


if __name__ == "__main__":
    unittest.main()
