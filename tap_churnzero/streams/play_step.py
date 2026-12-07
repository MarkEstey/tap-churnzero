from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class PlayStepStream(ChurnZeroStream):
    name = 'play_step'
    path = '/public/v1/PlayStep'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('Name', StringType, description="The name given to this step in the play editor (e.g. 'Customer Welcome Email')."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the PlayStep record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the PlayStep record was last modified. ISO 8601 formatted string."),
        Property('PlayId', IntegerType, description="The Id of the Play this step belongs to; see the Play entity."),
        Property('Sequence', IntegerType, description="The display/execution order of this step within the Play."),
        Property('StepType', StringType, description="The kind of action this step performs. Values: Task (create task), Announcement (in-app announcement), Email, UpdateAccount, UpdateContact, UpdateTag (add/remove tags), AddToPlay, RemoveFromPlay, AddToJourney, RemoveFromJourney, CallWebhook, Decision, UpdateCustomTable, Redirect, InternalEmail, UpdateRoundRobin (round robin team assignment), RotateRecord (rotate record assignment), AiEmail (AI-drafted email), LogActivity, Note, DynamicSlide, RunAgent, ChatNotification, AiNote (AI-published note)."),
        Property('Play', ObjectType(), description="The parent Play. Use $expand=Play to include it. References the Play object."),
    ).to_dict()
