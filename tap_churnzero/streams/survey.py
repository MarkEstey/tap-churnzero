from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-survey-get-all-surveys

class SurveyStream(ChurnZeroStream):
    name = 'survey'
    path = '/public/v1/Survey'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('CampaignStatus', StringType, description="The lifecycle status of the survey: Draft, Paused, Running, Complete, or Archived. Running surveys are actively sending (shown as Active in the ChurnZero UI)."),
        Property('CampaignType', StringType, description="How the survey dispatches: Periodic (recurring on a schedule), OnSegmentEntry (sends when a Contact or record enters a targeted Segment), External (responses collected outside ChurnZero and synced in), or Imported (historical responses imported from another platform)."),
        Property('DripOverMonths', IntegerType, description="The drip rate for a Periodic survey: the number of months (1, 3, or 6) the send is spread over, surveying a portion of the target population each day instead of sending to everyone at once. 0 means the survey sends to everyone at once."),
        Property('FollowActiveHours', BooleanType, description="Whether a segment-entry send is held until the account's active hours. When false the send goes out at the moment it is triggered. Only meaningful when SendBasedOn is \"Segment entry\" — scheduled-time surveys always report false."),
        Property('FollowUpQuestions', ArrayType(ObjectType(
            Property('Question', StringType, description="The text of the question."),
            Property('AnswerType', StringType, description="The type of answer associated with the question."),
        )), description="The follow-up questions asked after the recipient submits their score. Each has the question text and an AnswerType: Text, YesNo, Currency, Date, Number, Percent, SingleSelect, or MultiSelect. References the FollowUpQuestion object."),
        Property('IsActive', BooleanType, description="Whether the survey is actively processing recipients. When set to false the survey pauses in place: no new recipients enter and no further sends or reminders go out until it is reactivated."),
        Property('Name', StringType, description="The name of the survey, shown on the Surveys page in ChurnZero."),
        Property('RecurringEveryMonths', IntegerType, description="For Periodic surveys, the recurrence interval in months: how long after a recipient's previous survey they are surveyed again (e.g. 6 = re-surveyed six months later). 0 means a one-time survey."),
        Property('SegmentIds', ArrayType(IntegerType), description="The Ids of the Segments that define the survey's audience. Membership in any one of the listed Segments qualifies a recipient (OR logic)."),
        Property('SendBasedOn', StringType, description="What triggers the send: \"A scheduled time\" (the survey fires at its configured SendTime) or \"Segment entry\" (the survey fires when a recipient enters the targeted Segment)."),
        Property('SendDayType', StringType, description="Which days the survey may send on: Business (weekdays only) or Calendar (any day)."),
        Property('SendTime', DateTimeType, description="The clock time the survey is configured to send, in the survey's SendTimeZone (e.g. 09:30:00). Null when no send hour is set. Supports $select and $filter (including the range operators); sorting is not available on this property, because it is computed from the stored hour and minute rather than held as a single column."),
        Property('SendTimeZone', StringType, description="The time zone the survey's send time is expressed in, as an IANA time zone id (e.g. \"America/New_York\", \"Etc/UTC\"). Supports $select and $filter; filter with 'eq' and a full IANA id — the substring functions are not available, and sorting is not available on this property."),
        Property('SendToExistingSegmentMembers', BooleanType, description="For a segment-entry survey, whether recipients already in the targeted Segment when the survey was activated are surveyed, rather than only those who enter afterwards."),
        Property('Settings', ObjectType(
            Property('ChoiceCount', IntegerType, description="The number of choices available to answer a survey."),
            Property('AnswerType', StringType, description="The type of answer associated with the question."),
        ), description="Presentation settings for the survey's answer scale. For CSAT surveys, ChoiceCount is the number of answer choices (2, 3, or 5) and AnswerType is how the choices are presented (Number, Text, or Face). Other survey types report a placeholder 10-choice Number scale regardless of their actual scale (NPS is really 0-10, CES 1-7). References the SurveySettings object."),
        Property('SurveyQuestion', StringType, description="The text of the survey's primary question shown to recipients (e.g. the NPS question \"How likely is it that you would recommend ... ?\")."),
        Property('SurveyType', StringType, description="The type of the survey: NPS (loyalty, scored 0-10), CSAT (satisfaction), CES (effort, 1-7 scale), or Custom (multi-question survey; see the SurveyQuestion entity for its questions)."),
    ).to_dict()
