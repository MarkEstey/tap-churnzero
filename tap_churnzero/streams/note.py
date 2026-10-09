from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-note-get-all-notes

class NoteStream(ChurnZeroStream):
    name = 'note'
    path = '/public/v1/Note'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this Note is attached to; see the Account entity. A Note belongs to exactly one Account."),
        Property('Contacts', ArrayType(ObjectType()), description="The Contacts associated with this Note. Each entry is a Contact reference containing only Id and Name; fetch full Contact details from the Contact entity. References the RelatedContact object."),
        Property('Content', StringType, description="The content of the Note, as rich text. On write, markdown is accepted and converted to the HTML the in-app editor renders; HTML is stored as submitted. REST returns the stored HTML unless the request passes htmlFormat=markdown or htmlFormat=text; the MCP tools always return markdown."),
        Property('CrmId', StringType, description="The Id that this Note is linked to in an external source."),
        Property('Name', StringType, description="The name/subject of the Note."),
        Property('NoteDate', DateTimeType, description="The date associated with the Note, as distinct from when the record was created (ObjectCreatedDate). ISO 8601 formatted string."),
        Property('NoteTypeId', IntegerType, description="The Id of the Note Type that categorizes this Note; see the NoteType entity."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Note record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Note record was last modified. ISO 8601 formatted string."),
        Property('PublishDate', DateTimeType, description="The date/time the Note was published. Null while the Note is an unpublished draft; drafts are visible only to their author. ISO 8601 formatted string."),
        Property('Sentiment', StringType, description="The Engagement AI sentiment of this engagement, when the Engagement AI add-on is enabled and the engagement has been evaluated. Possible values: Negative, Mixed, Professional, Positive. Engagements that have not been evaluated return null. null is not itself filterable — the sentiment is read from a per-engagement record that exists only once an engagement has been evaluated, so there is nothing to match a null against. Note that 'Sentiment eq null' on the EngagementInsight entity is NOT an equivalent: that entity contains only engagements that already have a record, so it returns engagements recorded but not scored, never those that were never evaluated. Selectable via $select=Sentiment and filterable with eq/ne, e.g. $filter=Sentiment eq 'Positive'. Read-only and not sortable. To query or aggregate engagement sentiment across engagement types, use the EngagementInsight entity."),
        Property('Tags', ArrayType(StringType), description="The Tags associated with this Note, returned as a collection of tag name strings. Set-membership only: scalar operators (eq, ne, contains, in) are not supported. Filter with an any/all lambda, e.g. $filter=Tags/any(x: x eq 'value') to include or Tags/all(x: x ne 'value') to exclude — see $filter under Query Parameters."),
        Property('Tasks', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The id of the related task."),
            Property('Subject', StringType, description="The subject of the related task."),
        )), description="The Tasks associated with this Note (e.g. action items created from the Note). Each entry is a Task reference containing only Id and Subject; fetch full Task details from the Task entity. References the RelatedTask object."),
        Property('Topics', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The Id of the topic."),
            Property('Name', StringType, description="The name of the topic."),
            Property('Sentiment', StringType, description="The sentiment of this topic on this engagement, independent of the engagement's own Sentiment. Possible values: Negative, Mixed, Professional, Positive. null means no sentiment was recorded for this topic — it does not fall back to the engagement's sentiment. Not filterable or orderable."),
        )), description="The Engagement AI topics detected on this engagement, when the Engagement AI add-on is enabled. Each item is an EngagementTopic with Id, Name, and Sentiment — the topic's own sentiment on this engagement, null when none was recorded for it (it never falls back to the engagement's Sentiment). Returned via $select=Topics. Filter by topic membership with a lambda on the topic name: $filter=Topics/any(t: t/Name eq 'Renewal') (has topic), not Topics/any(t: t/Name eq 'Renewal') or Topics/all(t: t/Name ne 'Renewal') (does not have topic), or Topics/any() (has any topic). Discover the available topic names via the EngagementTopic entity. Set-membership only: scalar operators (eq, ne, contains, in) are not supported. Filter on the topic name with an any/all lambda, e.g. $filter=Topics/any(t: t/Name eq 'value') to include or Topics/all(t: t/Name ne 'value') to exclude — see $filter under Query Parameters. References the RelatedEngagementTopic object."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('NoteType@odata.navigationLink', StringType, description="References the NoteType object."),
    ).to_dict()
