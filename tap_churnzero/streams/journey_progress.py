from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeyprogress-get-all-journeyprogresses

class JourneyProgressStream(ChurnZeroStream):
    name = 'journey_progress'
    path = '/public/v1/JourneyProgress'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Account associated with this progress."),
        Property('BeginDate', DateTimeType, description="The date the Account entered the Journey. ISO 8601 formatted string."),
        Property('DaysIn', IntegerType, description="The number of days this Account has been in the Journey."),
        Property('DaysLeft', IntegerType, description="The number of days this Account has left for the Journey according to the epectation."),
        Property('DaysOver', IntegerType, description="The number of days this Account is over the expectation for the Journey."),
        Property('EndDate', DateTimeType, description="The date the Account ended the Journey. ISO 8601 formatted string."),
        Property('EvaluationDay', DateType, description="The day this Journey was evaluated for the Account."),
        Property('FailureComments', StringType, description="Free form comments associated with the Account failing the Journey."),
        Property('FailureReasons', StringType, description="The set of predefined reasons for failing the Journey."),
        Property('IsCompleted', BooleanType, description="True if the Account has completed the Journey."),
        Property('IsFailed', BooleanType, description="True if the Account has failed the Journey."),
        Property('JourneyId', IntegerType, description="The Journey associated with this progress."),
        Property('JourneyInstanceId', IntegerType, description="The JourneyInstance assocated with this progress"),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyProgress record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyProgress record was last modified. ISO 8601 formatted string."),
        Property('Status', StringType, description="The Account's status in the Journey."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
        Property('JourneyInstance@odata.navigationLink', StringType, description="References the JourneyInstance object."),
    ).to_dict()
