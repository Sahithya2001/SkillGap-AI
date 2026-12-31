import time
from ai_analyzer import client, api_model


def generate_ai_response(prompt):

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model=api_model,
                contents=prompt
            )

            return response.text

        except Exception as e:

            if "503" in str(e) and attempt < 2:
                time.sleep(2 ** (attempt + 1))
            else:
                raise e