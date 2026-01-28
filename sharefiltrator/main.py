from __future__ import annotations


import json
import logging
import asyncio
import argparse


logging.basicConfig(level=logging.INFO)
banner = f'''
   _____ _                    ______ _ _ _             _             
  / ____| |                  |  ____(_) | |           | |            
 | (___ | |__   __ _ _ __ ___| |__   _| | |_ _ __ __ _| |_ ___  _ __ 
  \___ \| '_ \ / _` | '__/ _ \  __| | | | __| '__/ _` | __/ _ \| '__|
  ____) | | | | (_| | | |  __/ |    | | | |_| | | (_| | || (_) | |   
 |_____/|_| |_|\__,_|_|  \___|_|    |_|_|\__|_|  \__,_|\__\___/|_|   
                                                              {version}
'''


parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers(dest='action')

parser.add_argument('rtfa', help='rtFa cookie value')
parser.add_argument('fedauth', help='FedAuth cookie value')
parser.add_argument('--user-agent', help='the user agent to use (default: msedge)')

parser_gather = subparsers.add_parser('gather', help='gather files matching your query', parents=[parser])
parser_gather.add_argument('domain', help='sharePoint domain (e.g., yourcompany.sharepoint.com)')
parser_gather.add_argument('--output_file', default='sharefiltrator.out', help='output file name for URLs')
parser_gather.add_argument('--query', help='custom search query to use')
parser_gather.add_argument('--preset', help='Preset file with a line seprated list of queries to run')
parser_gather.add_argument('--refinement_filters', help='Refinement filters to use')

parser_download = subparsers.add_parser('download', help='download files from a list', parents=[parser])
parser.add_argument('files', help='list of files obtained using the list action')
parser.add_argument('--outdir', help='Folder name to download files to')
parser.add_argument('--max_threads', default=DEFAULT_MAX_THREADS, type=int, help=f'Max threads to use for file downloads (default: {DEFAULT_MAX_THREADS})')
parser.add_argument('--max_size', default=DEFAULT_MAX_SIZE_MB, type=int, help=f'Max file size to download in MB (default: {DEFAULT_MAX_SIZE_MB} MB)')


async def try_download_files(session: requests.Session, site_urls: list, folder: str, threads: int) -> None:
    '''
    Try to download files from sharepoint.

    Parameters:
        session         current requests session
        site_urls       urls to download
        folder          folder to write files to
        threads         threads to use for download
    '''
    try:
        await download_files(site_urls, folder, threads)

    except Exception as e:
        logging.error(f'[-] Error during file download: {e}')


def process_search_results(session: requests.Session, query: Query, start_row: int, max_size: int) -> tuple[List[URL], int, Optional[int]]:
    '''
    '''


async def entry_point():
    '''
    '''
    print(banner)
    print("Author: Yehuda Smirnov (@Yudasm_)")
    print("Refactored by: Tobias Neitzel (@qtc_de)")

    args = get_args()

    preset = args.preset
    headers = HTTP_HEADERS

    if args.user_agent:
        headers['User-Agent'] = args.user_agent

    if args.action == 'gather':

        session = requests.Session()
        session.headers = headers

        session.cookies.set("rtFa", options.rtfa.strip('"').strip("'"), domain=options.domain)
        session.cookies.set("FedAuth", options.fedauth.strip('"').strip("'"), domain=options.domain)

        if preset:

            with open(preset, 'r') as file:
                json_data = json.load(file)

            queries = [Query.from_json(q.get('Request')) for q in json_data]

            for q in queries:

                logging.info(f'[+] Running query: {q}')
                q.run(session, args.domain)

        else:

            q = Query(args.query, args.refinement_filters, False)

            logging.info(f'[+] Running query: {q}')
            q.run(session, args.domain)

    elif args.action == 'download':
        raise NotImplemented()


def main():
    '''
    '''
    try:
        asyncio.run(entry_point())

    except SharePointAuthError:
        logging.error('Authentication failed. Check rtFa and FedAuth cookies.')
