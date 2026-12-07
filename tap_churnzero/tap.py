import json
import os.path

from singer_sdk import Tap
from singer_sdk.typing import *
from tap_churnzero.streams import *

class TapChurnZero(Tap):
    name = 'tap-churnzero'

    config_jsonschema = PropertiesList(
        Property('url_base', StringType, default='https://churnzero.net', description='Base url for the ChurnZero API'),
        Property('username', StringType, required=True, description='Username used to log in'),
        Property('api_key', StringType, secret=True, required=True, description='API Key for the user'),
        Property('start_date', DateTimeType, default='2015-06-01T00:00:00Z', description='The earliest record date to sync'),
        Property(
            'stream_type_conformance',
            StringType,
            allowed_values=['none', 'root_only', 'recursive'],
            default='root_only',
            description='The level of type conformance to apply to streams '
                '(see: https://sdk.meltano.com/en/latest/classes/singer_sdk.Stream.html#singer_sdk.Stream.TYPE_CONFORMANCE_LEVEL). '
                'Defaults to root_only. Must be one of: none, root_only, recursive',
        ),
        Property('stream_maps', ObjectType(), description='Inline stream maps (see: https://sdk.meltano.com/en/latest/stream_maps.html)'),
        Property('stream_map_config', ObjectType(), description='Inline stream maps config (see: https://sdk.meltano.com/en/latest/stream_maps.html)'),
    ).to_dict()

    def discover_streams(self):
        if os.path.exists('custom_lists.jsonl'):
            with open('custom_lists.jsonl', 'r') as file:
                custom_lists = [
                    json.loads(line)
                    for line in file.readlines()
                ]
            custom_list_streams = [
                CustomListStream(self, custom_list_stream_name=record['stream_name'], custom_list_identifier=record['identifier'])
                for record in custom_lists
            ]
        else:
            custom_list_streams = []

        default_streams = [
            AccountEngagementScoreStream(self),
            AccountStream(self),
            AgentStream(self),
            ChurnScoreCalculationStream(self),
            ChurnScoreFactorCalculationStream(self),
            ChurnScoreFactorStream(self),
            ChurnScoreStream(self),
            ContactStream(self),
            EngagementInsightStream(self),
            EngagementTopicStream(self),
            EventStream(self),
            EventTypeStream(self),
            JourneyInstanceStream(self),
            JourneyMilestoneAchievementStream(self),
            JourneyMilestoneProgressStream(self),
            JourneyMilestoneStepProgressStream(self),
            JourneyMilestoneStream(self),
            JourneyMilestoneTaskStream(self),
            JourneyProgressStream(self),
            JourneyStream(self),
            MeetingStream(self),
            MeetingTypeStream(self),
            MessageStream(self),
            NoteStream(self),
            NoteTypeStream(self),
            PlayProgressStream(self),
            PlayStepResultStream(self),
            PlayStepStream(self),
            PlayStream(self),
            ProductStream(self),
            ProductSubscriptionHistoryStream(self),
            SegmentColumnSetStream(self),
            SegmentStream(self),
            SignalStream(self),
            SuccessPlanAchievementStream(self),
            SuccessPlanGoalStream(self),
            SuccessPlanGoalTypeStream(self),
            SuccessPlanStream(self),
            SuccessPlanTaskStream(self),
            SuccessPlanTypeStream(self),
            SurveyAnswerStream(self),
            SurveyQuestionStream(self),
            SurveyResponseStream(self),
            SurveyStream(self),
            TaskPriorityStream(self),
            TaskStatusStream(self),
            TaskStream(self),
            UserAccountStream(self),
        ]

        return default_streams + custom_list_streams

if __name__ == '__main__':
    TapChurnZero.cli()
