from requests.auth import HTTPBasicAuth
from urllib.parse import urlparse, parse_qs

from singer_sdk.helpers._typing import TypeConformanceLevel
from singer_sdk.pagination import BaseAPIPaginator
from singer_sdk.streams import RESTStream

# Base API documentation: https://app.churnzero.net/developers

class ChurnZeroNextLinkPaginator(BaseAPIPaginator):
    def __init__(self):
        super().__init__(start_value=None)

    def get_next(self, response):
        next_link = response.json()['@odata.nextLink']
        return urlparse(next_link).query

    def has_more(self, response):
        return '@odata.nextLink' in response.json()

class ChurnZeroStream(RESTStream):
    records_jsonpath = '$.value[*]'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.TYPE_CONFORMANCE_LEVEL = {
            'none': TypeConformanceLevel.NONE,
            'root_only': TypeConformanceLevel.ROOT_ONLY,
            'recursive': TypeConformanceLevel.RECURSIVE,
        }.get(self.config['stream_type_conformance'])

    @property
    def url_base(self):
        return self.config['url_base']

    @property
    def authenticator(self):
        return HTTPBasicAuth(username=self.config['username'], password=self.config['api_key'])

    def get_new_paginator(self):
        return ChurnZeroNextLinkPaginator()

    def get_url_params(self, context, next_page_token):
        if next_page_token:
            return parse_qs(next_page_token)

        if self.replication_key:
            if self.is_timestamp_replication_key:
                return {
                    '$filter': f'{self.replication_key} ge {self.get_starting_timestamp(context).isoformat()}',
                    '$orderby': f'{self.replication_key}'
                }
            else:
                return {
                    '$filter': f'{self.replication_key} ge {self.get_starting_replication_key_value(context)}',
                    '$orderby': f'{self.replication_key}'
                }

        return {}
