from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class AgentRunStream(ChurnZeroStream):
    name = 'agent_run'
    path = '/public/v1/AgentRun'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AgentId', IntegerType, description="The Id of the Agent instance this run is of; see the Agent entity. Only the instances the Agent entity lists can be run."),
        Property('CompletedAt', DateTimeType, description="When the run finished, whether it succeeded or failed. Null while Running. ISO 8601 formatted string."),
        Property('EntityId', IntegerType, description="The Id of the record the agent runs against, within the type given by EntityTypeName — an Account Id or a Contact Id. One run targets exactly one record."),
        Property('EntityTypeName', StringType, description="The type of record the agent runs against: Account or Contact. Always the Agent's own EntityTypeName. Filterable with eq/ne."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the AgentRun record was created. ISO 8601 formatted string."),
        Property('QueuedAt', DateTimeType, description="When the run was claimed and its job enqueued. Set on a run started through the API or a profile Run Agent action; null on a run the job created for itself as it worked through a bulk batch. ISO 8601 formatted string."),
        Property('StartedAt', DateTimeType, description="When the job actually began running the agent against this record. Null while the run is queued but not yet picked up. ISO 8601 formatted string."),
        Property('Status', StringType, description="Where the run is. Values: Running (queued or in flight), Complete, Failed. A second run of the same agent against the same record is refused while one is Running."),
    ).to_dict()
