from bs4 import BeautifulSoup


class WebResponse:

    def __init__(self, response, elapsed):

        self.status_code = response.status_code

        self.headers = dict(response.headers)

        self.cookies = dict(response.cookies)

        self.body = response.text

        self.url = str(response.url)

        self.elapsed = elapsed

        self.length = len(response.text)

        soup = BeautifulSoup(response.text, "lxml")

        self.title = (
            soup.title.string.strip()
            if soup.title
            else ""
        )

        self.forms = soup.find_all("form")

        self.links = soup.find_all("a")

        self.scripts = soup.find_all("script")