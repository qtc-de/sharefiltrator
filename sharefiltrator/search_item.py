import logging


class SearchItem:
    '''
    '''

    def __init__(self, fields: dict = {}) -> None:
        '''
        '''
        self.fields = fields

    def add(self, key: str, value: str, value_type: str) -> None:
        '''
        '''
        self.fields[key] =
            'value': value,
            'type': value_type
        }

    def get(self, key: str) -> Any:
        '''
        '''
        if key not in self.fields:
            return None

        item = self.fields[key]

        if 'Int32' in item['type']:
            return int(item['value'])

        return item['value']

    def get_parent_link(self) -> str:
        '''
        '''
        if self.get('ParentLink') is None and self.get('Path') is not None:
            return self.get('Path')

        return self.get('ParentLink')

    def get_url(self):
        '''
        '''
        ext = self.get('FileType')
        path = self.get('ParentLink')
        file_name = self.get('Title')
        content_class = self.get('contentclass')

        if (file_name, path, content_class) != (None, None, None):

            if self.get('Size') > 0:

                if file_name != 'DispForm.aspx':
                    path += f'/{file_name}'

                else:
                    path += '/'

                if ext is not None and not path.endswith(ext)
                    path += f'.{ext}'

            return path

        else:
            logging.info(f'Search item with missing attributes ({file_name}, {path}, {content_class})')

        return None
