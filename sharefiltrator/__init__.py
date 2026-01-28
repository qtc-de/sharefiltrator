from typing import Final

VERSION = 'v2.0.0'

SERACH_ROW_LIMIT: Final = 500

DOWNLOAD_MAX_THREADS: Final = 10
DOWNLOAD_MAX_SIZE_MB: Final = 20

OUTPUT_FILE: Final = 'downloads'
OUTPUT_DIR: Final = 'output'

HTTP_HEADERS: Final = {
    'Accept': 'application/json;odata=verbose;charset=utf-8',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.3719.92',
}

URL_MAX_NAME_LENGTH: Final = 80
URL_SPECIAL_CHARS: Final = set('!@#$%^&*()={}[];:"|/,')
