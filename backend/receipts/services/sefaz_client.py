import requests

import requests


class SefazClient:
    DEFAULT_HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 "
            "(X11; Linux x86_64)"
        )
    }

    def get_html(self, url: str) -> str:
        """Fetch HTML content from NFC-e public URL."""

        response = requests.get(
            url=url,
            timeout=30,
            headers=self.DEFAULT_HEADERS,
        )

        response.raise_for_status()

        return response.text
