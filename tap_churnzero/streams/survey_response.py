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
        Property('AccountId', IntegerType, description="The Id of the Account this survey response rolls up to; see the Account entity."),
        Property('Comment', StringType, description="The raw text the Contact entered for the follow-up question, if any. FollowUpResponse holds the display-formatted version."),
        Property('ContactId', IntegerType, description="The Id of the Contact who received the survey; see the Contact entity."),
        Property('CustomTableEntity', StringType, description="Name of the custom table this survey response's additional association record belongs to (e.g. 'CustomListOpportunities'). Use this name with CustomTableRowId to fetch the record. Empty when the survey has no additional association."),
        Property('CustomTableRowId', IntegerType, description="The Id of the custom table record (additional association) this survey response was sent for. Use with CustomTableEntity to identify the record, or $expand=CustomTableRow to include it. Null when the survey has no additional association."),
        Property('FollowUpAnswerType', StringType, description="The data type of the follow-up answer: Text, YesNo, Currency, Date, Number, Percent, SingleSelect, or MultiSelect. Determines how FollowUpResponse is formatted."),
        Property('FollowUpQuestion', StringType, description="The text of the follow-up question asked after the score was submitted."),
        Property('FollowUpResponse', StringType, description="The Contact's answer to the follow-up question, formatted per FollowUpAnswerType (e.g. currency symbol prepended, percent sign appended, MultiSelect values joined with semicolons). Null when no follow-up answer was given."),
        Property('IsPending', BooleanType, description="Whether this recipient's scheduled send is still awaiting dispatch. False once the survey has been sent or the recipient is complete."),
        Property('NextReminderDate', DateTimeType, description="The date/time of this recipient's next scheduled send — the initial send or a follow-up reminder. Null when nothing is pending (e.g. after the Contact has responded or the reminder sequence is exhausted). ISO 8601 formatted string."),
        Property('ResponseDate', DateTimeType, required=True, description="The date/time the Contact submitted their response. Null until the Contact responds. ISO 8601 formatted string."),
        Property('ResponseSource', StringType, description="How the Contact responded: Email (survey link delivered by email) or Announcement (in-app survey). Null when there is no response yet, or when the response was imported or collected externally."),
        Property('Score', IntegerType, description="The numeric score the Contact submitted: 0-10 for NPS (Promoters 9-10, Passives 7-8, Detractors 0-6), 1-7 for CES, or a canonical 1-5 value for CSAT regardless of the configured choice count (a 2-choice CSAT stores 1 or 5; 3-choice stores 1, 3, or 5). For Custom surveys, always 1 (means completed — carries no rating). Null until the Contact responds."),
        Property('SentDate', DateTimeType, description="The date/time this recipient's survey was actually sent. Null while the send is still pending, and for responses that were imported or collected externally. Unlike NextReminderDate, this does not move once set. ISO 8601 formatted string."),
        Property('Sentiment', StringType, description="The Engagement AI sentiment of this engagement, when the Engagement AI add-on is enabled and the engagement has been evaluated. Possible values: Negative, Mixed, Professional, Positive. Engagements that have not been evaluated return null. null is not itself filterable — the sentiment is read from a per-engagement record that exists only once an engagement has been evaluated, so there is nothing to match a null against. Note that 'Sentiment eq null' on the EngagementInsight entity is NOT an equivalent: that entity contains only engagements that already have a record, so it returns engagements recorded but not scored, never those that were never evaluated. Selectable via $select=Sentiment and filterable with eq/ne, e.g. $filter=Sentiment eq 'Positive'. Read-only and not sortable. To query or aggregate engagement sentiment across engagement types, use the EngagementInsight entity."),
        Property('SurveyId', IntegerType, description="The Id of the Survey (campaign) this response belongs to; see the Survey entity."),
        Property('Topics', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The Id of the topic."),
            Property('Name', StringType, description="The name of the topic."),
            Property('Sentiment', StringType, description="The sentiment of this topic on this engagement, independent of the engagement's own Sentiment. Possible values: Negative, Mixed, Professional, Positive. null means no sentiment was recorded for this topic — it does not fall back to the engagement's sentiment. Not filterable or orderable."),
        )), description="The Engagement AI topics detected on this engagement, when the Engagement AI add-on is enabled. Each item is an EngagementTopic with Id, Name, and Sentiment — the topic's own sentiment on this engagement, null when none was recorded for it (it never falls back to the engagement's Sentiment). Returned via $select=Topics. Filter by topic membership with a lambda on the topic name: $filter=Topics/any(t: t/Name eq 'Renewal') (has topic), not Topics/any(t: t/Name eq 'Renewal') or Topics/all(t: t/Name ne 'Renewal') (does not have topic), or Topics/any() (has any topic). Discover the available topic names via the EngagementTopic entity. Set-membership only: scalar operators (eq, ne, contains, in) are not supported. Filter on the topic name with an any/all lambda, e.g. $filter=Topics/any(t: t/Name eq 'value') to include or Topics/all(t: t/Name ne 'value') to exclude — see $filter under Query Parameters. References the RelatedEngagementTopic object."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Contact@odata.navigationLink', StringType, description="References the Contact object."),
        Property('Survey@odata.navigationLink', StringType, description="References the Survey object."),
    ).to_dict()
