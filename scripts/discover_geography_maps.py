#!/usr/bin/env python3
"""Discover Commons maps and download only individually reviewed candidates.

Search results are candidates, not assertions of accuracy or licence validity.
Run discover, review the generated records, then run download with an explicitly
reviewed approvals JSON file. Existing assets are never overwritten.
"""
import argparse
import hashlib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = 'https://commons.wikimedia.org/w/api.php'
USER_AGENT = 'LakshyaGeographyMapResearch/1.0 (educational atlas; Wikimedia Commons API)'
QUERIES = {
    'rivers': 'river basin map geography', 'tributaries': 'river tributaries map',
    'mountains': 'mountain range physical geography map', 'passes': 'mountain passes map',
    'dams': 'dam reservoir map', 'lakes': 'lakes geography map',
    'national-parks': 'national parks map', 'soils': 'soil types map',
    'agriculture': 'agriculture crops map', 'minerals': 'mineral resources map',
    'climate': 'climate zones map', 'political': 'political geography map',
    'physical': 'physical geography map', 'world': 'world geography map',
    'historical': 'historical geography map', 'strategic': 'straits waterways map',
}
ALLOWED_EXT = {'.svg', '.png', '.jpg', '.jpeg'}


def plain(value):
    return html.unescape(re.sub(r'<[^>]+>', '', value or '')).strip()


def request(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': USER_AGENT}), timeout=35) as response:
                return response.read()
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt == 3:
                raise exc
            time.sleep(2 ** attempt)


def discover(args):
    candidates, rejected, seen, errors = [], [], set(), []
    for category, query in QUERIES.items():
        params = {'action': 'query', 'format': 'json', 'generator': 'search',
                  'gsrsearch': query + ' map', 'gsrnamespace': 6, 'gsrlimit': args.limit,
                  'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'origin': '*'}
        try:
            payload = json.loads(request(API + '?' + urllib.parse.urlencode(params)))
            if 'error' in payload:
                errors.append({'category': category, 'error': payload['error'].get('info', 'API error')})
                continue
            for page in payload.get('query', {}).get('pages', {}).values():
                title = page.get('title', '')
                info = (page.get('imageinfo') or [{}])[0]
                meta = info.get('extmetadata') or {}
                image_url = info.get('url', '')
                ext = Path(urllib.parse.urlparse(image_url).path).suffix.lower()
                licence = plain(meta.get('LicenseShortName', {}).get('value'))
                licence_url = meta.get('LicenseUrl', {}).get('value', '')
                artist = plain(meta.get('Artist', {}).get('value'))
                page_id = page.get('pageid')
                reason = None
                if page_id in seen:
                    reason = 'duplicate page'
                elif ext not in ALLOWED_EXT:
                    reason = 'unsupported format'
                elif ext != '.svg' and max(info.get('width', 0), info.get('height', 0)) < 1200:
                    reason = 'low resolution'
                elif not all([image_url, licence, artist]):
                    reason = 'missing source, licence or author metadata'
                if reason:
                    rejected.append({'title': title, 'category': category, 'reason': reason})
                    continue
                seen.add(page_id)
                candidates.append({'pageid': page_id, 'title': title, 'category': category,
                    'description_url': info.get('descriptionurl'), 'original_url': image_url,
                    'author': artist, 'licence': licence, 'licence_url': licence_url,
                    'width': info.get('width'), 'height': info.get('height'),
                    'description': plain(meta.get('ImageDescription', {}).get('value')),
                    'retrieved': date.today().isoformat(), 'review_status': 'pending',
                    'review_required': ['licence', 'relevance', 'accuracy', 'date', 'Indian boundaries where applicable']})
        except (OSError, ValueError) as exc:
            errors.append({'category': category, 'error': str(exc)})
        time.sleep(1)
    output = {'source': API, 'retrieved': date.today().isoformat(), 'candidates': candidates,
              'rejected': rejected, 'errors': errors}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{len(candidates)} pending candidates, {len(rejected)} rejected, {len(errors)} category errors; saved {args.output}')


def download(args):
    data = json.loads(args.approvals.read_text(encoding='utf-8'))
    for item in data.get('candidates', []):
        if item.get('review_status') != 'approved' or not all(item.get(key) for key in ('reviewer', 'review_date', 'review_notes')):
            continue
        url = item.get('original_url', '')
        parsed = urllib.parse.urlparse(url)
        ext = Path(parsed.path).suffix.lower()
        category = item.get('category')
        if parsed.scheme != 'https' or parsed.hostname != 'upload.wikimedia.org' or ext not in ALLOWED_EXT or category not in QUERIES:
            print('Skipped invalid URL or category:', item.get('title'), file=sys.stderr)
            continue
        # Do not embed active SVG markup without a separate sanitization review.
        if ext == '.svg':
            print('Skipped SVG: safe local rendering review required:', item.get('title'), file=sys.stderr)
            continue
        dest = ROOT / 'images' / 'geography' / category / (str(int(item['pageid'])) + ext)
        if dest.exists():
            print('Already exists:', dest.relative_to(ROOT))
            continue
        content = request(url)
        if len(content) > 25_000_000 or not (content.startswith(b'\x89PNG\r\n\x1a\n') or content.startswith(b'\xff\xd8\xff')):
            print('Skipped invalid or oversized image:', item.get('title'), file=sys.stderr)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open('xb') as stream:
            stream.write(content)
        item['local_path'] = str(dest.relative_to(ROOT))
        item['sha256'] = hashlib.sha256(content).hexdigest()
        print('Downloaded:', dest.relative_to(ROOT))
    args.approvals.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True)
    search = sub.add_parser('discover')
    search.add_argument('--limit', type=int, choices=range(1, 51), default=20)
    search.add_argument('--output', type=Path, default=ROOT / 'audit-reports' / 'geography-map-candidates.json')
    search.set_defaults(func=discover)
    get = sub.add_parser('download')
    get.add_argument('--approvals', type=Path, required=True)
    get.set_defaults(func=download)
    args = parser.parse_args()
    args.func(args)


if __name__ == '__main__':
    main()
