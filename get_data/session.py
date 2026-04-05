from requests import Session
from requests.exceptions import Timeout, ConnectionError
from retry import retry


class CustomSession:

    def __init__(self, session: Session):
        self._session = session
        self._session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Encoding': 'gzip, deflate, br',
            'Accept-Language': 'en-US,en;q=0.9',
            'Referer': 'https://finance.yahoo.com',
            'Origin': 'https://finance.yahoo.com',
            'Cache-Control': 'public, max-age=10, stale-while-revalidate=20',
            'X-Requested-With': 'XMLHttpRequest',
        })

    @property
    def session(self) -> Session:
        return self._session
    
    @session.setter
    def session(self, session: Session):
        if not isinstance(session, Session):
            raise ValueError("session must be an instance of requests.Session")
        self._session = session
    
    @retry(tries=3, delay=2, exceptions=(Timeout, ConnectionError))
    def get(self, url: str, **kwargs):
        return self._session.get(url, **kwargs)
    

custom_session = CustomSession(Session())


if __name__ == '__main__':
    pass
