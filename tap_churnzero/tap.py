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
        return [
            AccountStream(self),
            ChurnScoreStream(self),
            ChurnScoreCalculationStream(self),
            ChurnScoreFactorStream(self),
            ChurnScoreFactorCalculationStream(self),
            ContactStream(self),
            EventStream(self),
            EventTypeStream(self),
            JourneyStream(self),
            JourneyInstanceStream(self),
            JourneyMilestoneStream(self),
            JourneyMilestoneAchievementStream(self),
            JourneyMilestoneProgressStream(self),
            JourneyMilestoneStepProgressStream(self),
            JourneyMilestoneTaskStream(self),
            JourneyProgressStream(self),
            MeetingStream(self),
            MeetingTypeStream(self),
            MessageStream(self),
            NoteStream(self),
            NoteTypeStream(self),
            SegmentStream(self),
            SegmentColumnSetStream(self),
            SurveyStream(self),
            SurveyResponseStream(self),
            TaskStream(self),
            TaskPriorityStream(self),
            TaskStatusStream(self),
            UserAccountStream(self),
        ]

if __name__ == '__main__':
    TapChurnZero.cli()
