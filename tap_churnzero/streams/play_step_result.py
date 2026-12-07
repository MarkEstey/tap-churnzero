from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class PlayStepResultStream(ChurnZeroStream):
    name = 'play_step_result'
    path = '/public/v1/PlayStepResult'
    primary_keys = ['Id']
    replication_key = 'ObjectCreatedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account the step executed against; see the Account entity. Always set — contact- and custom-table-targeted steps also carry the related Account's Id."),
        Property('ContactId', IntegerType, description="The Id of the Contact the step executed against; see the Contact entity. Null when the step targeted an account or custom table record."),
        Property('CustomTableRowId', IntegerType, description="The Id of the custom table record the step executed against. Null when the step targeted an account or contact. The custom table the record belongs to is identified by the parent Play's CustomTableEntity."),
        Property('ObjectCreatedDate', DateTimeType, required=True, description="The date/time the PlayStepResult record was created. ISO 8601 formatted string."),
        Property('PlayId', IntegerType, description="The Id of the Play this result belongs to; see the Play entity."),
        Property('PlayStepId', IntegerType, description="The Id of the Play Step that produced this result; see the PlayStep entity."),
        Property('ResultType', StringType, description="The outcome of the step execution. Values: Fail, Success, Skipped, PartialUpdate."),
        Property('Play', ObjectType(), description="The parent Play. Use $expand=Play to include it. References the Play object."),
        Property('PlayStep', ObjectType(), description="The Play Step that produced this result. Use $expand=PlayStep to include it. References the PlayStep object."),
    ).to_dict()
