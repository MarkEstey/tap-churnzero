from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SignalStream(ChurnZeroStream):
    name = 'signal'
    path = '/public/v1/Signal'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this Signal is associated with, resolved from the entity the Signal attaches to; see the Account entity. Supports eq, ne, gt, ge, lt, le."),
        Property('Category', StringType, description="The category of this Signal. Possible values: Risk (e.g. disengagement or a lost executive sponsor), Opportunity (e.g. upsell or cross-sell potential)."),
        Property('Confidence', StringType, description="The producing agent's confidence in this Signal. Possible values, lowest to highest: Low, Medium, High."),
        Property('Details', StringType, description="Detailed information about this Signal, including context from the originating engagement that explains how the change was detected."),
        Property('EntityId', IntegerType, description="The Id of the entity this Signal references, within the type given by EntityTypeName. Signals can attach to an Account, a Contact, or a custom table row; AccountId is a filterable convenience over the same data."),
        Property('EntityTypeName', StringType, description="The type of entity this Signal references, as a label: 'Account', 'Contact', or the custom table's name as it appears in $metadata (e.g. 'CustomListProjects'). Filterable with eq/ne by any of those values, or by 'CustomTable' to match signals on any custom table."),
        Property('Impact', StringType, description="The estimated impact of this Signal on the account. Possible values, lowest to highest: Low, Medium, High."),
        Property('ObjectCreatedDate', DateTimeType, description="When this Signal was detected. Signals are created at detection time, so this is also the detection date. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Signal record was last modified. ISO 8601 formatted string."),
        Property('Priority', StringType, description="The urgency of acting on this Signal (its immediacy). Possible values, lowest to highest: Normal, Timely, Urgent."),
        Property('Recommendation', StringType, description="The producing agent's recommended next steps for acting on this Signal."),
        Property('RejectionDate', DateTimeType, description="When this Signal was rejected. Null unless State is Rejected. ISO 8601 formatted string."),
        Property('Source', StringType, description="The name of the AI agent or system that produced this Signal (e.g. 'Harbinger' for the churn-risk agent, 'Beacon' for the expansion-opportunity agent). An open set of strings, not a fixed enum."),
        Property('State', StringType, description="The state of this Signal. Possible values: Detected (active), Escalating (the situation is getting worse), Holding (the situation is unchanged), Easing (the situation is improving), Resolved (the situation is over and it resolved), NotRelevant (the situation is over without having needed resolving), Rejected (a user rejected the signal as inaccurate or irrelevant, removing it from views and the account's record). Resolved, NotRelevant and Rejected are terminal — anything new about the situation arrives as a new Signal."),
        Property('Subtype', StringType, description="The subtype classification of this Signal. Like Type, an open set of strings defined by the signal source."),
        Property('Summary', StringType, description="A brief summary of what this Signal detected and why it matters."),
        Property('Tags', ArrayType(ObjectType()), description="The names of the Tags applied to this Signal."),
        Property('Type', StringType, description="The type classification of this Signal. An open set of strings defined by the signal source (not a fixed enum) — e.g. AI-generated signals carry types produced during detection."),
        Property('Account', ObjectType(), description="The Account this Signal is associated with. Use $expand=Account to include it. References the Account object."),
    ).to_dict()
