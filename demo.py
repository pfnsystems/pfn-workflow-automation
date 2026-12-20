"""PFN independent demonstration: a local input-to-output workflow."""
import unittest

def make_queue(rows):
    accepted, rejected = [], []
    seen = set()
    for row in rows:
        ref = row.get("id")
        priority = row.get("priority")
        if not isinstance(ref, str) or not ref or priority not in ("high", "normal") or ref in seen:
            rejected.append(row)
            continue
        seen.add(ref)
        accepted.append({"id": ref, "priority": priority, "state": "review"})
    accepted.sort(key=lambda item: (item["priority"] != "high", item["id"]))
    return accepted, rejected

class WorkflowTests(unittest.TestCase):
    def test_priority(self):
        queue, errors = make_queue([{"id":"B","priority":"normal"},{"id":"A","priority":"high"}])
        self.assertEqual([row["id"] for row in queue], ["A","B"])
        self.assertEqual(errors, [])
    def test_duplicate(self):
        row = {"id":"A","priority":"normal"}
        queue, errors = make_queue([row, row])
        self.assertEqual(len(queue), 1)
        self.assertEqual(errors, [row])
    def test_invalid(self):
        self.assertEqual(make_queue([{"id":"A","priority":"unknown"}])[0], [])
    def test_no_input_mutation(self):
        row = {"id":"A","priority":"high"}
        make_queue([row])
        self.assertEqual(row, {"id":"A","priority":"high"})

if __name__ == "__main__":
    unittest.main(verbosity=2)
