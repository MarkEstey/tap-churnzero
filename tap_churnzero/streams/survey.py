from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-survey-get-all-surveys

class SurveyStream(ChurnZeroStream):
    name = 'survey'
    path = '/public/v1/Survey'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('CampaignStatus', StringType, description="The status of the survey. (Draft, Paused, Running, Complete, Archived)"),
        Property('CampaignType', StringType, description="The campaign type of the survey. (Standard, PointInTime, External)"),
        Property('DripOverMonths', IntegerType, description="The drip rate of the survey."),
        Property(
            'FollowUpQuestions',
            ArrayType(
                ObjectType(
                    Property('Question', StringType, description="The text of the question."),
                    Property('AnswerType', StringType, description="The type of answer associated with the question."),
                )
            ),
            description="References the object.",
        ),
        Property('IsActive', BooleanType, description="If the survey is active."),
        Property('Name', StringType, description="The name of the survey."),
        Property('RecurringEveryMonths', IntegerType, description="The number of months until the survey reoccurs."),
        Property('SegmentIds', ArrayType(IntegerType), description="References the object."),
        Property(
            'Settings',
            ObjectType(
                Property('ChoiceCount', IntegerType, description="The number of choices available to answer a survey."),
                Property('AnswerType', StringType, description="The type of answer associated with the question."),
            ),
            description="References the SurveySettings object.",
        ),
        Property('SurveyQuestion', StringType, description="The question of the survey."),
        Property('SurveyType', StringType, description="The type of the survey. (NPS, CSAT, CES)"),
    ).to_dict()
