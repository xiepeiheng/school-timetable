from rest_framework import serializers

from timetable.models import (
    CourseSession,
    ReportGroup,
    ScheduleTemplate,
    SchoolClass,
    Semester,
    Subject,
    Teacher,
    TeachingAssignment,
    TemplateEntry,
    TimeSlot,
)

# ────────────────────────── 基础资料 ──────────────────────────


class SemesterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Semester
        fields = ["id", "name", "start_date", "end_date"]


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ["id", "name", "color", "sort_order", "is_main", "is_active"]


class TeacherReadSerializer(serializers.ModelSerializer):
    subject_name = serializers.CharField(source="subject.name", read_only=True)

    class Meta:
        model = Teacher
        fields = [
            "id",
            "name",
            "subject",
            "subject_name",
            "note",
            "is_cross_grade",
            "full_load_score",
            "is_active",
        ]


class TeacherWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = [
            "id",
            "name",
            "subject",
            "note",
            "is_cross_grade",
            "full_load_score",
            "is_active",
        ]


class SchoolClassReadSerializer(serializers.ModelSerializer):
    homeroom_teacher_name = serializers.CharField(
        source="homeroom_teacher.name", read_only=True, default=""
    )

    class Meta:
        model = SchoolClass
        fields = [
            "id",
            "name",
            "grade",
            "homeroom_teacher",
            "homeroom_teacher_name",
            "sort_order",
            "is_key_class",
            "is_active",
        ]


class SchoolClassWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolClass
        fields = [
            "id",
            "name",
            "grade",
            "homeroom_teacher",
            "sort_order",
            "is_key_class",
            "is_active",
        ]


class ReportGroupSerializer(serializers.ModelSerializer):
    kind_display = serializers.CharField(
        source="get_kind_display", read_only=True
    )

    class Meta:
        model = ReportGroup
        fields = ["id", "kind", "kind_display", "sort_order"]


class TimeSlotSerializer(serializers.ModelSerializer):
    report_group_name = serializers.CharField(
        source="report_group.get_kind_display", read_only=True, default=""
    )

    class Meta:
        model = TimeSlot
        fields = [
            "id",
            "name",
            "sort_order",
            "coefficient",
            "report_group",
            "report_group_name",
            "is_active",
        ]


class TimeSlotReorderSerializer(serializers.Serializer):
    ids = serializers.ListField(child=serializers.IntegerField())


class TeachingAssignmentReadSerializer(serializers.ModelSerializer):
    school_class_name = serializers.CharField(
        source="school_class.name", read_only=True
    )
    subject_name = serializers.CharField(source="subject.name", read_only=True)
    teacher_name = serializers.CharField(source="teacher.name", read_only=True)

    class Meta:
        model = TeachingAssignment
        fields = [
            "id",
            "school_class",
            "school_class_name",
            "subject",
            "subject_name",
            "teacher",
            "teacher_name",
        ]


class TeachingAssignmentWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeachingAssignment
        fields = ["id", "school_class", "subject", "teacher"]


class TeachingAssignmentBulkItemSerializer(serializers.Serializer):
    school_class = serializers.IntegerField()
    subject = serializers.IntegerField()
    teacher = serializers.IntegerField(allow_null=True)


class ClearClassAssignmentsSerializer(serializers.Serializer):
    school_class = serializers.IntegerField()


# ────────────────────────── 模板 ──────────────────────────


class TemplateEntryReadSerializer(serializers.ModelSerializer):
    school_class_name = serializers.CharField(
        source="school_class.name", read_only=True
    )
    time_slot_name = serializers.CharField(source="time_slot.name", read_only=True)
    subject_name = serializers.CharField(source="subject.name", read_only=True)

    class Meta:
        model = TemplateEntry
        fields = [
            "id",
            "template",
            "school_class",
            "school_class_name",
            "weekday",
            "time_slot",
            "time_slot_name",
            "subject",
            "subject_name",
        ]


class TemplateEntryWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = TemplateEntry
        fields = ["id", "template", "school_class", "weekday", "time_slot", "subject"]


class TemplateEntryBulkItemSerializer(serializers.Serializer):
    template = serializers.IntegerField()
    school_class = serializers.IntegerField()
    weekday = serializers.IntegerField(min_value=1, max_value=7)
    time_slot = serializers.IntegerField()
    subject = serializers.IntegerField(allow_null=True, required=False)


class TemplateDuplicateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100, required=False, allow_blank=True)


class ScheduleTemplateReadSerializer(serializers.ModelSerializer):
    entry_count = serializers.IntegerField(read_only=True)
    class_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = ScheduleTemplate
        fields = [
            "id",
            "name",
            "note",
            "is_default",
            "created_at",
            "entry_count",
            "class_count",
        ]


class ScheduleTemplateWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScheduleTemplate
        fields = ["id", "name", "note", "is_default"]


class CreateFromWeekSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    note = serializers.CharField(required=False, allow_blank=True, default="")
    start_date = serializers.DateField(help_text="必须为周一")
    end_date = serializers.DateField(help_text="必须为周日")
    is_default = serializers.BooleanField(default=False)


class ApplyTemplateSerializer(serializers.Serializer):
    template = serializers.IntegerField()
    start_date = serializers.DateField()
    end_date = serializers.DateField()
    overwrite = serializers.BooleanField(default=True)


# ────────────────────────── 课程记录 ──────────────────────────


class CourseSessionReadSerializer(serializers.ModelSerializer):
    time_slot_name = serializers.CharField(source="time_slot.name", read_only=True)
    school_class_name = serializers.CharField(
        source="school_class.name", read_only=True
    )
    subject_name = serializers.CharField(source="subject.name", read_only=True)
    teacher_name = serializers.CharField(
        source="teacher.name", read_only=True, default=""
    )

    class Meta:
        model = CourseSession
        fields = [
            "id",
            "date",
            "time_slot",
            "time_slot_name",
            "school_class",
            "school_class_name",
            "subject",
            "subject_name",
            "teacher",
            "teacher_name",
            "flag",
            "source",
            "note",
        ]


class CourseSessionWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseSession
        fields = [
            "id",
            "date",
            "time_slot",
            "school_class",
            "subject",
            "teacher",
            "flag",
            "source",
            "note",
        ]

    def validate_school_class(self, value):
        if value is not None and not value.is_active:
            raise serializers.ValidationError("班级已停用，不能排课或删课")
        return value

    def validate(self, attrs):
        current_class = getattr(self.instance, "school_class", None)
        new_class = attrs.get("school_class", current_class)
        for school_class in (current_class, new_class):
            if school_class is not None and not school_class.is_active:
                raise serializers.ValidationError("班级已停用，不能排课或删课")
        return attrs


class CourseSessionBulkWriteItemSerializer(serializers.Serializer):
    date = serializers.DateField()
    time_slot = serializers.IntegerField()
    school_class = serializers.IntegerField()
    subject = serializers.IntegerField(allow_null=True)
    teacher = serializers.IntegerField(allow_null=True, required=False)
    flag = serializers.CharField(required=False)
    note = serializers.CharField(required=False, allow_blank=True)


class SwapSessionsSerializer(serializers.Serializer):
    sessions = serializers.ListField(
        child=serializers.IntegerField(), min_length=2, max_length=2
    )


class ClearRangeSerializer(serializers.Serializer):
    start_date = serializers.DateField()
    end_date = serializers.DateField()
    school_classes = serializers.ListField(
        child=serializers.IntegerField(), required=False, default=list
    )
    time_slots = serializers.ListField(
        child=serializers.IntegerField(), required=False, default=list
    )


class CopyDaySerializer(serializers.Serializer):
    source_date = serializers.DateField()
    target_date = serializers.DateField()
    school_classes = serializers.ListField(
        child=serializers.IntegerField(), required=False, default=list
    )
    time_slots = serializers.ListField(
        child=serializers.IntegerField(), required=False, default=list
    )


class ApplyTemplateCellSerializer(serializers.Serializer):
    template = serializers.IntegerField()
    target_date = serializers.DateField()
    time_slot = serializers.IntegerField()
    source_weekday = serializers.IntegerField(min_value=1, max_value=7)
    school_classes = serializers.ListField(
        child=serializers.IntegerField(), required=False, default=list
    )
    overwrite = serializers.BooleanField(default=False)


class ApplySubjectCellSerializer(serializers.Serializer):
    target_date = serializers.DateField()
    time_slot = serializers.IntegerField()
    subject = serializers.IntegerField()
    school_classes = serializers.ListField(
        child=serializers.IntegerField(), required=False, default=list
    )
    overwrite = serializers.BooleanField(default=False)


# ────────────────────────── 课表查看 ──────────────────────────


class TimetableQuerySerializer(serializers.Serializer):
    start_date = serializers.DateField()
    end_date = serializers.DateField()
