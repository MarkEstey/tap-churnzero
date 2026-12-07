from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class AgentStream(ChurnZeroStream):
    name = 'agent'
    path = '/public/v1/Agent'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="The Id of this agent instance — the value AgentRun.AgentId takes."),
        Property('Category', StringType, description="The grouping the in-app picker files this agent under (e.g. its function). Null when the agent declares none."),
        Property('CreditsPerRun', DecimalType, description="The estimated AI credits one run of this agent against one record consumes. For a chained agent this is the whole chain's cost, not the agent's base cost — it is the same estimate the credit check gates on. Null when it cannot be estimated."),
        Property('Description', StringType, description="What the agent does, as shown under its name in the in-app picker."),
        Property('EntityTypeName', StringType, description="The type of record this agent runs against: Account or Contact. Send it as AgentRun.EntityTypeName, with the record's Id as AgentRun.EntityId; a run against any other type is refused. Filterable with eq, ne or in (e.g. EntityTypeName eq 'Contact' lists the agents a contact can be run through)."),
        Property('Headline', StringType, description="The agent's one-line tagline, as the in-app agent marketplace card shows it under the name — e.g. 'Pass the pre-sale context, not just the customer'. Null when the agent declares none."),
        Property('IsActive', BooleanType, description="Always true on this entity set — an inactive instance cannot be run on demand and is not listed."),
        Property('LastRunDate', DateTimeType, description="When this instance last ran, by any route (on demand, or an earlier scheduled configuration). ISO 8601 formatted string."),
        Property('Mission', StringType, description="What the agent does, in its own voice and at length: the marketplace card's 'My job is to…' text, as Markdown. Read this before choosing an agent — Description is the one-liner, this is the full account of the agent's job, its method, and the data it reads."),
        Property('Name', StringType, description="The agent instance's name, falling back to the agent's own name when the instance was not given one. This is the label the in-app Run Agent picker shows."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Agent record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, description="The date/time the Agent record was last modified. ISO 8601 formatted string."),
        Property('Outcome', StringType, description="What one run produces, as Markdown — usually a bulleted list: the notes, account or contact attributes, and fields the agent writes, named individually. This is the agent's own statement of its output, so it says what will change on the record before a run is started."),
        Property('SupportsBulkRuns', BooleanType, description="True if this instance is configured to allow bulk runs across a segment in the app. The API's AgentRun entity runs one record at a time regardless, so this is informational."),
        Property('UseCases', StringType, description="The agent's use-case labels, comma-delimited — e.g. 'Account Planning, Risk Mitigation, Stakeholder Mapping'. The same labels the marketplace card lists, useful for matching an agent to a job. Null when the agent declares none."),
    ).to_dict()
