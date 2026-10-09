from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-task-get-all-tasks

class TaskStream(ChurnZeroStream):
    name = 'task'
    path = '/public/v1/Task'
    primary_keys = ['Id']
    replication_key= 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this Task is associated with; see the Account entity."),
        Property('CloseDate', DateTimeType, description="The date/time the Task was closed. Null while the Task is still open. ISO 8601 formatted string."),
        Property('Comments', StringType, description="Free-form comment text describing the Task in more detail than the Subject."),
        Property('ContactId', IntegerType, description="The Id of the primary Contact associated with this Task; see the Contact entity."),
        Property('CrmId', StringType, description="The Id that this Task is linked to in an external source."),
        Property('DueDate', DateTimeType, description="The date/time the Task is due. ISO 8601 formatted string."),
        Property('IsClosed', BooleanType, description="True if the Task is closed. Set automatically from whether the Task's status has IsClosed = true; a completed Task is referred to as an Activity."),
        Property('IsHighPriority', BooleanType, description="True if the Task is high priority (see also TaskPriorityId)."),
        Property('JourneyId', IntegerType, description="The Id of the Journey this Task belongs to, when the Task was created by a Journey milestone."),
        Property('JourneyMilestoneId', IntegerType, description="The Id of the Journey Milestone that generated this Task."),
        Property('MeetingId', IntegerType, description="The Id of the Meeting this Task is associated with, when the Task was created from a Meeting."),
        Property('NoteId', IntegerType, description="The Id of the Note this Task is associated with, when the Task was created from a Note."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Task record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Task record was last modified. ISO 8601 formatted string."),
        Property('PlayId', IntegerType, description="The Id of the Play that generated this Task, when the Task was created by a Play step."),
        Property('PlayStepId', IntegerType, description="The Id of the Play Step that generated this Task."),
        Property('Sentiment', StringType, description="The Engagement AI sentiment of this engagement, when the Engagement AI add-on is enabled and the engagement has been evaluated. Possible values: Negative, Mixed, Professional, Positive. Engagements that have not been evaluated return null. null is not itself filterable — the sentiment is read from a per-engagement record that exists only once an engagement has been evaluated, so there is nothing to match a null against. Note that 'Sentiment eq null' on the EngagementInsight entity is NOT an equivalent: that entity contains only engagements that already have a record, so it returns engagements recorded but not scored, never those that were never evaluated. Selectable via $select=Sentiment and filterable with eq/ne, e.g. $filter=Sentiment eq 'Positive'. Read-only and not sortable. To query or aggregate engagement sentiment across engagement types, use the EngagementInsight entity."),
        Property('SignalId', IntegerType, description="The Id of the Signal this Task is associated with, when the Task was created in response to a Signal."),
        Property('Subject', StringType, description="The subject of the Task — a short title of the action to perform (e.g. 'Schedule a follow-up call')."),
        Property('SuccessPlanGoalId', IntegerType, description="The Id of the Success Plan Goal this Task is a task step on; see the SuccessPlanGoal entity. Only a goal that has been started holds its task steps as Tasks — while it is Not Started its task steps are not Tasks."),
        Property('SuccessPlanId', IntegerType, description="The Id of the Success Plan this Task belongs to, when the Task is part of a Success Plan; see the SuccessPlan entity. A Task that is a task step on a goal carries that goal's plan."),
        Property('TaskPriorityId', IntegerType, description="The Id of this Task's priority (its urgency, e.g. High, Normal, Low); see the TaskPriority entity."),
        Property('TaskStatusId', IntegerType, description="The Id of this Task's status (its completion state, e.g. Not Started, In Progress, Completed); see the TaskStatus entity."),
        Property('UserAccountId', IntegerType, description="The Id of the UserAccount that owns this Task (the assignee); see the UserAccount entity."),
        Property('Topics', ArrayType(ObjectType(
            Property('Id', IntegerType, description="The Id of the topic."),
            Property('Name', StringType, description="The name of the topic."),
            Property('Sentiment', StringType, description="The sentiment of this topic on this engagement, independent of the engagement's own Sentiment. Possible values: Negative, Mixed, Professional, Positive. null means no sentiment was recorded for this topic — it does not fall back to the engagement's sentiment. Not filterable or orderable."),
        )), description="The Engagement AI topics detected on this engagement, when the Engagement AI add-on is enabled. Each item is an EngagementTopic with Id, Name, and Sentiment — the topic's own sentiment on this engagement, null when none was recorded for it (it never falls back to the engagement's Sentiment). Returned via $select=Topics. Filter by topic membership with a lambda on the topic name: $filter=Topics/any(t: t/Name eq 'Renewal') (has topic), not Topics/any(t: t/Name eq 'Renewal') or Topics/all(t: t/Name ne 'Renewal') (does not have topic), or Topics/any() (has any topic). Discover the available topic names via the EngagementTopic entity. Set-membership only: scalar operators (eq, ne, contains, in) are not supported. Filter on the topic name with an any/all lambda, e.g. $filter=Topics/any(t: t/Name eq 'value') to include or Topics/all(t: t/Name ne 'value') to exclude — see $filter under Query Parameters. References the RelatedEngagementTopic object."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Contact@odata.navigationLink', StringType, description="References the Contact object."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
        Property('TaskPriority@odata.navigationLink', StringType, description="References the TaskPriority object."),
        Property('TaskStatus@odata.navigationLink', StringType, description="References the TaskStatus object."),
        Property('Note@odata.navigationLink', StringType, description="References the Note object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
        Property('Meeting@odata.navigationLink', StringType, description="The Meeting this Task is associated with, when the Task was created from a Meeting; the navigation form of MeetingId. References the Meeting object."),
    ).to_dict()
