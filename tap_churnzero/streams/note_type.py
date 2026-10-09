from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-notetype-get-all-notetypes

class NoteTypeStream(ChurnZeroStream):
    name = 'note_type'
    path = '/public/v1/NoteType'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsActive', BooleanType, description="True if the Note Type is active."),
        Property('IsDefault', BooleanType, description="True if this Note Type is the tenant's default type."),
        Property('Name', StringType, description="The display name of the Note Type (e.g. Status Meeting, Case Study, Internal Update)."),
    ).to_dict()
