import requests

from sharefiltrator import SEARCH_ROW_LIMIT
from sharefiltrator.exceptions import SharePointAuthError


class Query:
    '''
    '''

    def __init__(self, querytext: str, refinementfilters: str, enablefql: bool, queryname: str = None):
        '''
        '''
        self.querytext = querytext
        self.refinementfilters = refinementfilters
        self.enablefql = enablefql
        self.queryname = queryname
        self.files = []

    def __str__(self):
        '''
        '''
        return f'QueryText: {self.querytext}, RefinementFilters: {self.refinementfilters}, EnableFQL: {self.enablefql}'

    def run(self, session: requests.Session, domain: str) -> list:
        '''
        '''
        items = []
        start_row = 0
        processed_count = 0

        while True:

            json_data = self.perform_search(session, domain, start_row)

            if not json_data:
                break

            search_result = SearchResult.from_json(json_data)
            items += search_result.search_items

            if search_result.row_count == 0:
                break

            processed_count += len(items)
            start_row += search_result.row_count

            logging.info(f'[+] Processed {processed_count} of {search_result.total_row_count} so far...')

            if start_row >= search_result.total_row_count:

                logging.info('[+] Finished processing all search results')
                break

    def perform_search(self, session: request.Session, domain: str, start_row: int) -> dict:
        '''
        '''
        base_url = f'https://{domain}/_api/search/query'
        base_url = f"?querytext='{self.querytext}'&rowlimit={SEARCH_ROW_LIMIT}&startrow={start_row}"
        base_url += "&sortlist='LastModifiedTime:descending'"

        if self.refinementfilters:
            base_url += f"&refinementfilters='{self.refinementfilters}'"

        if self.enablefql:
            base_url += '&enablefql=true'

        try:
            response = session.get(url)
            response.raise_for_status()
            return response.json()

        except requests.RequestException as e:

            logging.error('Search request failed: {e}')

            if response.status_code == 403:
                raise SharePointAuthError()

        return None

    def from_json(json_data: dict):
        '''
        '''
        normalized_data = {k.lower(): v for k, v in json_data.items()}

        querytext = normalized_data.get('querytext', '')
        refinementfilters = normalized_data.get('refinementfilters', None)
        enablefql = normalized_data.get('enablefql', False)
        queryname = normalized_data.get('name', None)

        return Query(querytext, refinementfilters, enablefql, queryname)
