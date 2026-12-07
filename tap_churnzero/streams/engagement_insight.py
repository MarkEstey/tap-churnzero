from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class EngagementInsightStream(ChurnZeroStream):
    name = 'engagement_insight'
    path = '/public/v1/EngagementInsight'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this engagement belongs to."),
        Property('EngagementDate', DateTimeType, description="The date/time the underlying engagement occurred. ISO 8601 formatted string."),
        Property('EngagingContactId', IntegerType, description="The Id of the Contact who initiated the engagement (e.g. the sender of an email)."),
        Property('EngagingUserAccountId', IntegerType, description="The Id of the User who initiated the engagement (e.g. the sender of an email)."),
        Property('EntityId', IntegerType, description="The Id of the parent engagement (e.g. the Meeting Id or Note Id) within the type given by EntityTypeName."),
        Property('EntityTypeName', StringType, description="The type of the parent engagement, as a label: 'Meeting', 'Note', 'Message', 'Task', 'SurveyResponse', or the custom table's name. Filterable with eq/ne by any of those values, or by 'CustomTable' to match engagements on any custom table. Also usable as an $apply groupby key (e.g. groupby((EntityTypeName,Sentiment),aggregate($count as N)) for sentiment by engagement type); the group keys returned are the same labels the filter accepts."),
        Property('LastEvaluationDate', DateTimeType, description="The date/time sentiment was last evaluated for this engagement. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="When this result last changed (the analysis is re-evaluated as the underlying engagement changes). There is no creation timestamp on this entity. ISO 8601 formatted string."),
        Property('OriginalSentiment', StringType, description="The AI-evaluated sentiment before any manual correction. Possible values: Negative, Mixed, Professional, Positive; null means evaluated with no sentiment determined, not unevaluated."),
        Property('Sentiment', StringType, description="The AI-evaluated sentiment of the engagement. Possible values: Negative, Mixed, Professional, Positive. null means the engagement WAS evaluated but no sentiment was determined (the text carried no signal) — it does NOT mean unevaluated: a row exists here only once an engagement has been evaluated, so Sentiment eq null returns the evaluated-but-unscored set and cannot surface an engagement that was never evaluated. Filterable here (e.g. Sentiment eq 'Negative', or eq null / ne null) and this is the entity to use to aggregate engagement sentiment across Meetings/Notes/Messages/Tasks/SurveyResponses. The inline Sentiment on those entities supports eq/ne against a value, but not against null."),
        Property('SentimentSource', StringType, description="What text was sent for analysis. Meetings: 'Transcript' or 'Notes'. Support tickets: 'Ticket and comments' or 'Ticket only'; 'Conversation and replies' or 'Conversation only' for an Intercom conversation; 'Case and comments' or 'Case only' for a Salesforce case. null for other engagement types and for tickets analyzed before the label was recorded."),
        Property('Topics', ArrayType(ObjectType()), description="The topics detected on this engagement. Each item is an EngagementTopic with Id, Name, and Sentiment — the topic's own sentiment on this engagement, null when none was recorded for it or per-topic sentiment is not available for this tenant (it never falls back to the engagement's Sentiment). Not filterable, orderable, or navigable — $expand is not supported on this entity. References the RelatedEngagementTopic object."),
        Property('TopicsEvaluationDate', StringType, description="The date/time topics were last evaluated for this engagement. ISO 8601 formatted string."),
    ).to_dict()
