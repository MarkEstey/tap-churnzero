from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SurveyQuestionStream(ChurnZeroStream):
    name = 'survey_question'
    path = '/public/v1/SurveyQuestion'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AnswerType', StringType, description="The type of answer the question collects: TextShort, TextParagraph, YesNo, Date, Number, SingleSelect, MultiSelect, or RatingScale. Determines which field on SurveyAnswer holds the response (AnswerBool for YesNo, AnswerDate for Date, AnswerNumber for Number and RatingScale, Answer otherwise)."),
        Property('GroupId', IntegerType, description="The Id of the question group this question belongs to, if any."),
        Property('HelpText', StringType, description="Optional help text shown beneath the question."),
        Property('HighScoreText', StringType, description="The label shown at the high end of a RatingScale question. Null for other answer types."),
        Property('IsHidden', BooleanType, description="Whether this question is hidden from respondents."),
        Property('IsRequired', BooleanType, description="Whether respondents are required to answer this question to complete the survey."),
        Property('LowScoreText', StringType, description="The label shown at the low end of a RatingScale question. Null for other answer types."),
        Property('Name', StringType, description="The internal column name / display label for this question."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SurveyQuestion record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SurveyQuestion record was last modified. ISO 8601 formatted string."),
        Property('QuestionText', StringType, description="The full text of the question shown to respondents."),
        Property('RatingMax', IntegerType, description="The highest value on a RatingScale question (0-10 range). Null for other answer types."),
        Property('RatingMin', IntegerType, description="The lowest value on a RatingScale question (0-10 range). Null for other answer types."),
        Property('RatingType', StringType, description="How a RatingScale question is presented: Faces (expression faces), Stars, Rating (numeric scale), or Text (custom text options). Null for other answer types."),
        Property('Sequence', IntegerType, description="The display order of the question within the survey (ascending)."),
        Property('SurveyId', IntegerType, description="The Id of the Custom Survey this question belongs to; see the Survey entity."),
        Property('AnswerChoices', ArrayType(StringType), description="The selectable choices for SingleSelect and MultiSelect questions. Null for other answer types."),
        Property('RatingLabels', ArrayType(StringType), description="The per-choice labels for a RatingScale question with RatingType Text. Null otherwise."),
        Property('Survey', ObjectType(), description="References the Survey object."),
    ).to_dict()
