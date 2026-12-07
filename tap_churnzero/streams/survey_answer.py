from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SurveyAnswerStream(ChurnZeroStream):
    name = 'survey_answer'
    path = '/public/v1/SurveyAnswer'
    primary_keys = ['Id']
    replication_key = 'ResponseDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this answer rolls up to; see the Account entity."),
        Property('Answer', StringType, description="The answer as text, populated for every answer type (dates as yyyy-MM-dd, numbers and booleans in string form). For MultiSelect questions this is a JSON array of the selected values."),
        Property('AnswerBool', BooleanType, description="The boolean answer for YesNo questions. Null for other answer types."),
        Property('AnswerDate', DateTimeType, description="The date answer for Date questions. Null for other answer types. ISO 8601 formatted string."),
        Property('AnswerNumber', DecimalType, description="The numeric answer for Number and RatingScale questions. Null for other answer types."),
        Property('ContactId', IntegerType, description="The Id of the Contact who submitted this answer; see the Contact entity."),
        Property('IsLatest', BooleanType, description="True on answers belonging to the Contact's most recent response to this survey; all answers from earlier recurrences are false. The flag is cleared per survey and Contact, so a question skipped in the latest response has no true row."),
        Property('ResponseDate', DateTimeType, required=True, description="The date and time the answer was submitted. ISO 8601 formatted string."),
        Property('SurveyId', IntegerType, description="The Id of the Survey (campaign) this answer belongs to; see the Survey entity."),
        Property('SurveyQuestionId', IntegerType, description="The ID of the SurveyQuestion this answer responds to. Use $expand=Question to include the question."),
        Property('SurveyResponseId', IntegerType, description="The ID of the SurveyResponse (the recipient's submission) this answer belongs to. Use $expand=SurveyResponse to include it."),
        Property('Contact', ObjectType(), description="References the Contact object."),
        Property('Question', ObjectType(), description="The SurveyQuestion this answer responds to. Use $expand=Question to include it. References the SurveyQuestion object."),
        Property('SurveyResponse', ObjectType(), description="The SurveyResponse this answer belongs to. Use $expand=SurveyResponse to include it. References the SurveyResponse object."),
    ).to_dict()
