from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-meetingtype-get-all-meetingtypes

class MeetingTypeStream(ChurnZeroStream):
    name = 'meeting_type'
    path = '/public/v1/MeetingType'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsActive', BooleanType, description="True if the Meeting Type is active."),
        Property('IsDefault', BooleanType, description="True if this is the default Meeting Type; new Meetings are assigned the default type automatically until a user changes it."),
        Property('Name', StringType, description="The display name of the Meeting Type (e.g. Status Meeting, QBR, Kickoff)."),
    ).to_dict()
