from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-meeting-get-all-meetings

class MeetingStream(ChurnZeroStream):
    name = 'meeting'
    path = '/public/v1/Meeting'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the primary Account associated with this Meeting; see the Account entity."),
        Property('CallUrl', StringType, description="A link to the Meeting's call recording, populated by the Zoom, Gong, and Chorus integrations. Null when no recording link is available (Teams-sourced Meetings do not populate it)."),
        Property('Content', StringType, description="The Meeting's notes content, as rich text (HTML). AI-generated summaries from call-recording integrations are added to these notes after the meeting completes."),
        Property('EndDate', DateTimeType, description="The date/time the Meeting ends. ISO 8601 formatted string."),
        Property('IsAllDay', BooleanType, description="True if the Meeting is an all-day event (no specific start/end time within the day)."),
        Property('Link', StringType, description="The link associated with the Meeting."),
        Property('Location', StringType, description="The location of the Meeting — a physical place or a meeting link."),
        Property('MeetingTypeId', IntegerType, description="The Id of the Meeting Type that classifies this Meeting (e.g. Status Meeting, QBR); see the MeetingType entity."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Meeting record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Meeting record was last modified. ISO 8601 formatted string."),
        Property('Organizer', StringType, description="The organizer's email address, as text from the source calendar (for manually created Meetings, the creating user's email)."),
        Property('Sentiment', StringType, description="The Engagement AI sentiment of this engagement, when the Engagement AI add-on is enabled and the engagement has been evaluated. Possible values: Negative, Mixed, Professional, Positive. Engagements that have not been evaluated return null. null is not itself filterable — the sentiment is read from a per-engagement record that exists only once an engagement has been evaluated, so there is nothing to match a null against. Note that 'Sentiment eq null' on the EngagementInsight entity is NOT an equivalent: that entity contains only engagements that already have a record, so it returns engagements recorded but not scored, never those that were never evaluated. Selectable via $select=Sentiment and filterable with eq/ne, e.g. $filter=Sentiment eq 'Positive'. Read-only and not sortable. To query or aggregate engagement sentiment across engagement types, use the EngagementInsight entity."),
        Property('SourceId', IntegerType, description="The identifier of the source that created the Meeting: 1 = Google, 2 = Outlook, 3 = Chorus, 4 = Gong, 5 = Manual, 6 = Zoom, 7 = Teams."),
        Property('StartDate', DateTimeType, description="The date/time the Meeting starts. ISO 8601 formatted string."),
        Property('StatusId', IntegerType, description="The identifier of the Meeting's status: 1 = Scheduled, 2 = Completed, 3 = Canceled, 4 = No Show."),
        Property('Subject', StringType, description="The subject/title of the Meeting."),
        Property('Summary', StringType, description="An AI-generated summary of the Meeting, populated by call-recording integrations when available."),
        Property('Tasks', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The id of the related task."),
            Property('Subject', StringType, description="The subject of the related task."),
        )), description="Collection of Tasks linked to this Meeting, returned only when requested via $select=Tasks. Each item is a RelatedTask containing only Id and Subject; to retrieve full Task fields, fetch each Task by Id from the Tasks entity. Not filterable or orderable. References the RelatedTask object."),
        Property('UserAccountId', IntegerType, description="The Id of the User Account that owns this Meeting; see the UserAccount entity."),
        Property('Attendees', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The id of the person."),
            Property('Name', StringType, description="The name of the person."),
            Property('Email', StringType, description="The email address of the person."),
            Property('PersonType', StringType, description="The type of person. Possible values are 'Contact' or 'User'."),
        )), description="Collection of people invited to the Meeting (Contacts and Users), returned only when requested via $select=Attendees. Each item is a RelatedPerson with Id, Name, Email, and PersonType ('Contact' or 'User'). Not filterable or orderable; to filter Meetings by attendee, use the ContactId, ContactName, or UserAccountName virtual filter properties. References the RelatedPerson object."),
        Property('Topics', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The Id of the topic."),
            Property('Name', StringType, description="The name of the topic."),
            Property('Sentiment', StringType, description="The sentiment of this topic on this engagement, independent of the engagement's own Sentiment. Possible values: Negative, Mixed, Professional, Positive. null means no sentiment was recorded for this topic — it does not fall back to the engagement's sentiment. Not filterable or orderable."),
        )), description="The Engagement AI topics detected on this engagement, when the Engagement AI add-on is enabled. Each item is an EngagementTopic with Id, Name, and Sentiment — the topic's own sentiment on this engagement, null when none was recorded for it (it never falls back to the engagement's Sentiment). Returned via $select=Topics. Filter by topic membership with a lambda on the topic name: $filter=Topics/any(t: t/Name eq 'Renewal') (has topic), not Topics/any(t: t/Name eq 'Renewal') or Topics/all(t: t/Name ne 'Renewal') (does not have topic), or Topics/any() (has any topic). Discover the available topic names via the EngagementTopic entity. Set-membership only: scalar operators (eq, ne, contains, in) are not supported. Filter on the topic name with an any/all lambda, e.g. $filter=Topics/any(t: t/Name eq 'value') to include or Topics/all(t: t/Name ne 'value') to exclude — see $filter under Query Parameters. References the RelatedEngagementTopic object."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
        Property('MeetingType@odata.navigationLink', StringType, description="References the MeetingType object."),
    ).to_dict()
