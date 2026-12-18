
import unittest

from llm_client import LLMProvider, LLMClient


# Fake provider for testing without calling a real API
class FakeProvider(LLMProvider):

    def generate(self, prompt):
        return "Fake response: " + prompt


class TestLLMClient(unittest.TestCase):

    def test_generate(self):
        provider = FakeProvider()
        client = LLMClient(provider)

        result = client.generate("Hello")

        self.assertEqual(result, "Fake response: Hello")


if __name__ == "__main__":
    unittest.main()

