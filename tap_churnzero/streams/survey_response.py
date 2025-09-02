from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-surveyresponse-get-all-surveyresponses

class SurveyResponseStream(ChurnZeroStream):
    name = 'survey_response'
    path = '/public/v1/SurveyResponse'
    primary_keys = ['Id']
    replication_key = 'ResponseDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The ID of the Account associated with this survey response."),
        Property('Comment', StringType, description="The comment that was given for the survey response."),
        Property('ContactId', IntegerType, description="The ID of the Contact associated with this survey response."),
        Property('FollowUpAnswerType', StringType, description="The data type of the follow up answer. (Text, YesNo, Currency, Date, Number, Percent, SingleSelect, MultiSelect)"),
        Property('FollowUpQuestion', StringType, description="The follow up question associated with this survey response."),
        Property('FollowUpResponse', StringType, description="The response to the follow up question."),
        Property('NextReminderDate', DateTimeType, description="The date the next reminder will occur. ISO 8601 formatted string."),
        Property('ResponseDate', DateTimeType, required=True, description="The date that the response was created. ISO 8601 formatted string."),
        Property('ResponseSource', StringType, description="The source of the survey response. (Announcement, Email)"),
        Property('Score', IntegerType, description="The score that was given for the survey response."),
        Property('SurveyId', IntegerType, description="The ID of the Survey associated with this survey response."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Contact@odata.navigationLink', StringType, description="References the Contact object."),
        Property('Survey@odata.navigationLink', StringType, description="References the Survey object."),
    ).to_dict()
