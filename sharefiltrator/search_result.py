import json
import logging


class SearchResult:
    '''
    '''

    def __init__(self, rows: list, total_row_count: int) -> None:
        '''
        '''
        self.rows = rows
        self.row_count = len(rows)
        self.total_row_count = len(rows)
        self.search_items = []

        for row in self.rows:

            item = SearchItem()

            for cell in row['Cells']['results']:
                item.add(cell['Key'], cell['Value'], cell['ValueType'])

            self.search_items.append(item)

    def from_json(json_data: json) -> SearchResult:
        '''
        '''
        try:
            query_result = json_data['d']['query']['PrimaryQueryResult']['RelevantResults']

            total_row_count = query_result['TotalRows']
            rows = query_result['Table']['Rows']['results']

            return SearchResult(rows, total_row_count)

        except KeyError as e:

            logging.error(f'Missing key {e} in SearchResult.')
            logging.debug(json.dumps(json_data))

            raise SearchResultFormatError()
