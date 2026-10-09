from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-message-get-all-messages

class MessageStream(ChurnZeroStream):
    name = 'message'
    path = '/public/v1/Message'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AnnouncementPosition', StringType, description="Where an in-app announcement appears in the customer's app. PanelOnly means it is filed in the Success Center panel and never popped in-app. Null for emails."),
        Property('Bounced', BooleanType, description="True if the message bounced (the mail provider could not deliver it). Only tracked for messages sent through ChurnZero; not populated for messages imported from external mail systems (e.g. Gmail, Outlook). If the tenant is configured with a custom SendGrid API key, ChurnZero does not receive bounce notifications and this field may be inaccurate; Sent, Read, Clicked, and Unsubscribed remain accurate."),
        Property('BouncedDate', DateTimeType, description="The date/time the message bounced. Sourced from the Bounced action on the message; null if the message did not bounce. Only tracked for messages sent through ChurnZero; not populated for messages imported from external mail systems (e.g. Gmail, Outlook). If the tenant is configured with a custom SendGrid API key, ChurnZero does not receive bounce notifications and this field may be inaccurate. Filterable but NOT sortable (lives on a related action row) — filter by a window for recency rather than $orderby. ISO 8601 formatted string."),
        Property('Clicked', BooleanType, description="True once a link in the message has been clicked at least once. Always set for messages sent through ChurnZero; may also be set for messages imported from external mail systems (e.g. Gmail, Outlook) depending on what the importer records."),
        Property('ClickedDate', DateTimeType, description="The date/time of the most recent link click. Sourced from the latest Clicked action on the message; null if no link has been clicked. Only tracked for messages sent through ChurnZero; not populated for messages imported from external mail systems (e.g. Gmail, Outlook). Filterable but NOT sortable (lives on a related action row) — filter by a window for recency rather than $orderby. ISO 8601 formatted string."),
        Property('Content', StringType, description="The body of the message. HTML by default; pass htmlFormat=markdown or htmlFormat=text on the request to convert."),
        Property('CrmId', StringType, description="The Id of the corresponding record in a connected external system (e.g. the CRM email or activity record)."),
        Property('DeliveryDate', DateTimeType, description="The date/time the message was scheduled to be delivered (or when an in-app announcement was published). ISO 8601 formatted string."),
        Property('EmailFromAddress', StringType, description="The From email address shown to recipients."),
        Property('EmailFromName', StringType, description="The From display name shown to recipients alongside EmailFromAddress."),
        Property('ExpiryDate', DateTimeType, description="When an in-app announcement stops being shown. Null for emails and for announcements with no expiry. ISO 8601 formatted string."),
        Property('MeetingId', IntegerType, description="The Id of the Meeting this message is associated with, when the message is a meeting invite or recap; see the Meeting entity."),
        Property('MessageDraftId', IntegerType, description="The Id of the draft this message was sent from, if it went through review; see the EmailDraft / AnnouncementDraft entities. Null for a message that was never drafted (most Play-sent mail) and for imported mail."),
        Property('NoteId', IntegerType, description="The Id of the Note this message is associated with, when the message was logged from a Note; see the Note entity."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Message record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Message record was last modified. ISO 8601 formatted string."),
        Property('PlayId', IntegerType, description="The Id of the Play that triggered this message, when the message was sent as part of a Play; see the Play entity."),
        Property('PlayStepId', IntegerType, description="The Id of the Play Step that triggered this message, when the message was sent as part of a Play; see the PlayStep entity."),
        Property('Read', BooleanType, description="True once the recipient has opened the message at least once. Always set for messages sent through ChurnZero; may also be set for messages imported from external mail systems (e.g. Gmail, Outlook) depending on what the importer records."),
        Property('ReadDate', DateTimeType, description="The date/time of the most recent open. Sourced from the latest Read action on the message; null if never opened. Only tracked for messages sent through ChurnZero; not populated for messages imported from external mail systems (e.g. Gmail, Outlook). Filterable but NOT sortable (lives on a related action row) — filter by a window for recency rather than $orderby. ISO 8601 formatted string."),
        Property('Sent', BooleanType, description="True once the message has been handed off to the mail provider for delivery. Always set for messages sent through ChurnZero; may also be set for messages imported from external mail systems (e.g. Gmail, Outlook) depending on what the importer records."),
        Property('SentDate', DateTimeType, description="The date/time the message was sent. Sourced from the latest Sent action on the message; null until Sent is true. Only tracked for messages sent through ChurnZero; not populated for messages imported from external mail systems (e.g. Gmail, Outlook). Filterable but NOT sortable — it lives on a related action row, not the Message, so there is no column to $orderby. To get RECENT sends, filter by a window — e.g. Sent eq true and SentDate ge <iso-date> — instead of sorting; if you need an ordered result, $orderby DeliveryDate or ObjectCreatedDate (both sortable). ISO 8601 formatted string."),
        Property('Sentiment', StringType, description="The Engagement AI sentiment of this engagement, when the Engagement AI add-on is enabled and the engagement has been evaluated. Possible values: Negative, Mixed, Professional, Positive. Engagements that have not been evaluated return null. null is not itself filterable — the sentiment is read from a per-engagement record that exists only once an engagement has been evaluated, so there is nothing to match a null against. Note that 'Sentiment eq null' on the EngagementInsight entity is NOT an equivalent: that entity contains only engagements that already have a record, so it returns engagements recorded but not scored, never those that were never evaluated. Selectable via $select=Sentiment and filterable with eq/ne, e.g. $filter=Sentiment eq 'Positive'. Read-only and not sortable. To query or aggregate engagement sentiment across engagement types, use the EngagementInsight entity."),
        Property('SignalId', IntegerType, description="The Id of the Signal this message is associated with, when the message was sent in response to a Signal; see the Signal entity."),
        Property('SpamReport', BooleanType, description="True if the message was reported as spam by a recipient."),
        Property('Subject', StringType, description="The subject line of the message (or the title for in-app announcements)."),
        Property('SuccessPlanId', IntegerType, description="The Id of the Success Plan this message is associated with, when the message was sent in the context of a Success Plan; see the SuccessPlan entity."),
        Property('SurveyResponseId', IntegerType, description="The Id of the SurveyResponse this message is associated with, when the message is a survey invitation or reminder; see the SurveyResponse entity."),
        Property('ThreadId', StringType, description="Identifier that groups related messages into the same email thread (replies and forwards share a ThreadId)."),
        Property('Type', StringType, description="The kind of message: Announcement (in-app announcement), Email (sent through ChurnZero), Gmail or Outlook (imported from a connected mailbox), Hubspot (imported from HubSpot), or InternalEmail (email to ChurnZero Users rather than customer Contacts)."),
        Property('Unsubscribed', BooleanType, description="True if a recipient unsubscribed in response to this message. Always set for messages sent through ChurnZero; may also be set for messages imported from external mail systems (e.g. Gmail, Outlook) depending on what the importer records."),
        Property('UnsubscribedDate', DateTimeType, description="The date/time the recipient unsubscribed. Sourced from the Unsubscribed action on the message; null if no recipient unsubscribed. Only tracked for messages sent through ChurnZero; not populated for messages imported from external mail systems (e.g. Gmail, Outlook). Filterable but NOT sortable (lives on a related action row) — filter by a window for recency rather than $orderby. ISO 8601 formatted string."),
        Property('ToRecipients', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The id of the person."),
            Property('Name', StringType, description="The name of the person."),
            Property('Email', StringType, description="The email address of the person."),
            Property('PersonType', StringType, description="The type of person. Possible values are 'Contact' or 'User'."),
        )), description="The people addressed on the To line of the message. Each entry is a Contact or User; check PersonType to distinguish. References the RelatedPerson object."),
        Property('FromRecipients', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The id of the person."),
            Property('Name', StringType, description="The name of the person."),
            Property('Email', StringType, description="The email address of the person."),
            Property('PersonType', StringType, description="The type of person. Possible values are 'Contact' or 'User'."),
        )), description="The sender(s) of the message, as shown on the From line. Each entry is a Contact or User; check PersonType to distinguish. References the RelatedPerson object."),
        Property('CcRecipients', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The id of the person."),
            Property('Name', StringType, description="The name of the person."),
            Property('Email', StringType, description="The email address of the person."),
            Property('PersonType', StringType, description="The type of person. Possible values are 'Contact' or 'User'."),
        )), description="The people carbon-copied (Cc) on the message. Each entry is a Contact or User; check PersonType to distinguish. References the RelatedPerson object."),
        Property('BccRecipients', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The id of the person."),
            Property('Name', StringType, description="The name of the person."),
            Property('Email', StringType, description="The email address of the person."),
            Property('PersonType', StringType, description="The type of person. Possible values are 'Contact' or 'User'."),
        )), description="The people blind-carbon-copied (Bcc) on the message. Bcc recipients are not visible to other recipients. Each entry is a Contact or User; check PersonType to distinguish. References the RelatedPerson object."),
        Property('Topics', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The Id of the topic."),
            Property('Name', StringType, description="The name of the topic."),
            Property('Sentiment', StringType, description="The sentiment of this topic on this engagement, independent of the engagement's own Sentiment. Possible values: Negative, Mixed, Professional, Positive. null means no sentiment was recorded for this topic — it does not fall back to the engagement's sentiment. Not filterable or orderable."),
        )), description="The Engagement AI topics detected on this engagement, when the Engagement AI add-on is enabled. Each item is an EngagementTopic with Id, Name, and Sentiment — the topic's own sentiment on this engagement, null when none was recorded for it (it never falls back to the engagement's Sentiment). Returned via $select=Topics. Filter by topic membership with a lambda on the topic name: $filter=Topics/any(t: t/Name eq 'Renewal') (has topic), not Topics/any(t: t/Name eq 'Renewal') or Topics/all(t: t/Name ne 'Renewal') (does not have topic), or Topics/any() (has any topic). Discover the available topic names via the EngagementTopic entity. Set-membership only: scalar operators (eq, ne, contains, in) are not supported. Filter on the topic name with an any/all lambda, e.g. $filter=Topics/any(t: t/Name eq 'value') to include or Topics/all(t: t/Name ne 'value') to exclude — see $filter under Query Parameters. References the RelatedEngagementTopic object."),
        Property('SurveyResponse@odata.navigationLink', StringType, description="References the SurveyResponse object."),
        Property('Meeting@odata.navigationLink', StringType, description="References the Meeting object."),
        Property('Note@odata.navigationLink', StringType, description="References the Note object."),
    ).to_dict()
