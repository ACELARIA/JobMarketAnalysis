import requests


class AIService:

    def __init__(self):
        self.url = "http://localhost:11434/api/chat"
        self.model = "qwen3.5:4b"

    def ask(self, prompt):

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "think": False,
            "options": {
                "temperature": 0,
                "num_predict": 250
            }
        }

        print("\n===================================")
        print("Connecting to Ollama...")
        print("Model :", self.model)
        print("===================================\n")

        try:

            response = requests.post(
                self.url,
                json=payload,
                timeout=300
            )

            response.raise_for_status()

            data = response.json()

            print("Response received from Ollama.")
            print("Response successfully parsed.\n")

            if "message" not in data:
                raise ValueError("Invalid response received from Ollama.")

            if "content" not in data["message"]:
                raise ValueError("No response content returned by Ollama.")

            return data["message"]["content"]

        except requests.exceptions.Timeout:

            print("\nERROR: Ollama request timed out.")
            raise

        except requests.exceptions.ConnectionError:

            print("\nERROR: Unable to connect to Ollama.")
            print("Make sure 'ollama serve' is running.")
            raise

        except requests.exceptions.HTTPError as e:

            print("\nHTTP Error:", e)
            raise

        except ValueError as e:

            print("\nResponse Error:", e)
            raise

        except Exception as e:

            print("\nUnexpected Error:")
            print(e)
            raise