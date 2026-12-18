import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "examples"))
import client


class BuildRequestTest(unittest.TestCase):
    def test_payload_shape(self):
        payload = client.build_request("a lighthouse", "recombination")
        self.assertEqual(payload["method"], "tools/call")
        self.assertEqual(payload["params"]["name"], "generate_image_prompt")
        self.assertEqual(
            payload["params"]["arguments"],
            {"inspiration": "a lighthouse", "mode": "recombination"},
        )


class ExtractTextTest(unittest.TestCase):
    def test_returns_first_text_block(self):
        result = {"content": [{"type": "text", "text": "SUBJECT: lighthouse"}]}
        self.assertEqual(client.extract_text(result), "SUBJECT: lighthouse")

    def test_error_result_raises_with_reason(self):
        result = {
            "isError": True,
            "content": [{"type": "text", "text": "STORY_SCENE_INVALID"}],
        }
        with self.assertRaises(RuntimeError):
            client.extract_text(result)


if __name__ == "__main__":
    unittest.main()
