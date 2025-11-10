from typing import Any
from requests.adapters import HTTPAdapter
from requests.exceptions import RequestException, ConnectTimeout
from urllib3.util.retry import Retry
import requests

from app.config.settings import settings
from app.config.logging import logger

class HttpClient:
    def __init__(
        self,
        connect_timeout: int = settings.CONNECT_TIMEOUT,
        read_timeout: int = settings.READ_TIMEOUT,
        enable_retry: bool = settings.ENABLE_RETRY,
    ):
        self.timeout = (connect_timeout, read_timeout)
        self.enable_retry = enable_retry

    def _create_session(self) -> requests.Session:
        session = requests.Session()

        if self.enable_retry:
            retry = Retry(
                total=2,
                backoff_factor=0.2,
                status_forcelist=[429, 500, 502, 503, 504],
                allowed_methods=["GET", "POST"],
                raise_on_status=False,
            )

            adapter = HTTPAdapter(max_retries=retry)

            session.mount("https://", adapter)
            session.mount("http://", adapter)

        session.headers.update({"Connection": "keep-alive"})

        return session

    def get(self, url: str, **kwargs) -> dict[str, Any] | None:
        try:
            with self._create_session() as session:
                response = session.get(url, timeout=self.timeout, **kwargs)
                response.raise_for_status()

                return response.json()
            
        except ConnectTimeout as e:
            logger.error("GET timeout", url=url, exception=str(e))

            return None
        
        except RequestException as e:

            logger.error("GET failed", url=url, exception=str(e))
            
            return None