# -*- coding: utf-8 -*-
"""
Unit tests for database models.
Tests all model classes, relationships, and methods.
"""

import pytest
from datetime import datetime, date
from app import db
from app.models import (
    User, PartyMember, PartyBranch, PartyFee, News,
    LearningMaterial, StudyRecord, Meeting, Activity, ActivityParticipant
)


class TestUserModel:
    """Tests for User model."""

    def test_create_user(self, app):
        """Test creating a new user."""
        with app.app_context():
            user = User(
                username='newuser',
                name='新用户',
                role='member'
            )
            user.set_password('testpassword')
            db.session.add(user)
            db.session.commit()

            assert user.id is not None
            assert user.username == 'newuser'
            assert user.name == '新用户'
            assert user.role == 'member'
            assert user.created_at is not None

    def test_password_hashing(self, app):
        """Test password hashing and verification."""
        with app.app_context():
            user = User(username='test', name='Test')
            user.set_password('mypassword')

            assert user.password_hash != 'mypassword'
            assert user.check_password('mypassword') is True
            assert user.check_password('wrongpassword') is False

    def test_user_is_authenticated(self, app):
        """Test UserMixin is_authenticated property."""
        with app.app_context():
            user = User(username='auth_test', name='Auth Test')
            user.set_password('password')
            db.session.add(user)
            db.session.commit()

            assert user.is_authenticated is True
            assert user.is_active is True
            assert user.is_anonymous is False

    def test_user_party_member_relationship(self, app, init_database):
        """Test relationship between User and PartyMember."""
        with app.app_context():
            user = User.query.filter_by(username='testuser').first()
            assert user.party_member is not None
            assert user.party_member.name == '张三'


class TestPartyBranchModel:
    """Tests for PartyBranch model."""

    def test_create_branch(self, app):
        """Test creating a party branch."""
        with app.app_context():
            branch = PartyBranch(
                name='测试党支部',
                description='这是一个测试党支部',
                established_date=date(2023, 1, 1)
            )
            db.session.add(branch)
            db.session.commit()

            assert branch.id is not None
            assert branch.name == '测试党支部'
            assert branch.established_date == date(2023, 1, 1)

    def test_branch_members_relationship(self, app, init_database):
        """Test relationship between PartyBranch and members."""
        with app.app_context():
            branch = PartyBranch.query.first()
            assert len(branch.members) >= 1
            assert branch.members[0].branch_id == branch.id


class TestPartyMemberModel:
    """Tests for PartyMember model."""

    def test_create_member(self, app, init_database):
        """Test creating a party member."""
        with app.app_context():
            branch = PartyBranch.query.first()
            member = PartyMember(
                name='测试党员',
                gender='女',
                member_type='正式党员',
                phone='13600136000',
                email='test@example.com',
                position='副教授',
                education='硕士研究生',
                branch_id=branch.id,
                join_date=date(2015, 7, 1)
            )
            db.session.add(member)
            db.session.commit()

            assert member.id is not None
            assert member.status == 'active'
            assert member.department == '数学与计算机科学系'

    def test_member_default_values(self, app):
        """Test default values for party member."""
        with app.app_context():
            member = PartyMember(name='默认测试')
            db.session.add(member)
            db.session.commit()

            assert member.status == 'active'
            assert member.department == '数学与计算机科学系'
            assert member.created_at is not None

    def test_member_branch_relationship(self, app, init_database):
        """Test relationship between PartyMember and PartyBranch."""
        with app.app_context():
            member = PartyMember.query.filter_by(name='张三').first()
            assert member.branch is not None
            assert member.branch.name == '教师第一党支部'

    def test_member_fee_records(self, app, init_database):
        """Test fee_records relationship."""
        with app.app_context():
            member = PartyMember.query.first()
            assert member.fee_records is not None


class TestPartyFeeModel:
    """Tests for PartyFee model."""

    def test_create_fee(self, app, init_database):
        """Test creating a party fee record."""
        with app.app_context():
            member = PartyMember.query.first()
            fee = PartyFee(
                member_id=member.id,
                amount=15.0,
                fee_month='2024-06',
                status='unpaid'
            )
            db.session.add(fee)
            db.session.commit()

            assert fee.id is not None
            assert fee.amount == 15.0
            assert fee.status == 'unpaid'

    def test_fee_payment(self, app, init_database):
        """Test updating fee payment status."""
        with app.app_context():
            fee = PartyFee.query.first()
            fee.status = 'paid'
            fee.payment_date = date.today()
            db.session.commit()

            updated_fee = PartyFee.query.get(fee.id)
            assert updated_fee.status == 'paid'
            assert updated_fee.payment_date == date.today()

    def test_fee_member_relationship(self, app, init_database):
        """Test relationship between PartyFee and PartyMember."""
        with app.app_context():
            fee = PartyFee.query.first()
            assert fee.member is not None
            assert fee.member.name == '张三'


class TestNewsModel:
    """Tests for News model."""

    def test_create_news(self, app, init_database):
        """Test creating a news article."""
        with app.app_context():
            admin = User.query.filter_by(username='admin').first()
            news = News(
                title='测试新闻',
                content='新闻内容详情',
                category='党建动态',
                author_id=admin.id,
                is_top=False,
                status='published'
            )
            db.session.add(news)
            db.session.commit()

            assert news.id is not None
            assert news.views == 0
            assert news.is_top is False

    def test_news_author_relationship(self, app, init_database):
        """Test relationship between News and User."""
        with app.app_context():
            news = News.query.filter_by(status='published').first()
            assert news.author is not None
            assert news.author.username == 'admin'

    def test_news_view_count(self, app, init_database):
        """Test incrementing view count."""
        with app.app_context():
            news = News.query.first()
            original_views = news.views
            news.views += 1
            db.session.commit()

            assert news.views == original_views + 1


class TestLearningMaterialModel:
    """Tests for LearningMaterial model."""

    def test_create_material(self, app):
        """Test creating learning material."""
        with app.app_context():
            material = LearningMaterial(
                title='学习资料标题',
                content='学习资料内容',
                category='重要讲话',
                material_type='video',
                source='新华网',
                is_required=False
            )
            db.session.add(material)
            db.session.commit()

            assert material.id is not None
            assert material.views == 0

    def test_material_defaults(self, app):
        """Test default values for learning material."""
        with app.app_context():
            material = LearningMaterial(
                title='测试',
                content='内容'
            )
            db.session.add(material)
            db.session.commit()

            assert material.is_required is False
            assert material.views == 0


class TestStudyRecordModel:
    """Tests for StudyRecord model."""

    def test_create_study_record(self, app, init_database):
        """Test creating a study record."""
        with app.app_context():
            member = PartyMember.query.first()
            material = LearningMaterial.query.first()

            record = StudyRecord(
                member_id=member.id,
                material_id=material.id,
                duration=30,
                notes='学习笔记内容',
                completed=True
            )
            db.session.add(record)
            db.session.commit()

            assert record.id is not None
            assert record.study_date is not None

    def test_study_record_relationships(self, app, init_database):
        """Test StudyRecord relationships."""
        with app.app_context():
            member = PartyMember.query.first()
            material = LearningMaterial.query.first()

            record = StudyRecord(
                member_id=member.id,
                material_id=material.id
            )
            db.session.add(record)
            db.session.commit()

            assert record.member is not None
            assert record.material is not None


class TestMeetingModel:
    """Tests for Meeting model."""

    def test_create_meeting(self, app):
        """Test creating a meeting."""
        with app.app_context():
            meeting = Meeting(
                title='新会议',
                meeting_type='支委会',
                meeting_date=datetime(2024, 12, 25, 14, 0),
                location='会议室',
                content='会议内容',
                status='scheduled'
            )
            db.session.add(meeting)
            db.session.commit()

            assert meeting.id is not None
            assert meeting.status == 'scheduled'

    def test_meeting_defaults(self, app):
        """Test default values for meeting."""
        with app.app_context():
            meeting = Meeting(
                title='默认测试',
                meeting_date=datetime.now()
            )
            db.session.add(meeting)
            db.session.commit()

            assert meeting.status == 'scheduled'

    def test_meeting_complete(self, app, init_database):
        """Test completing a meeting."""
        with app.app_context():
            meeting = Meeting.query.filter_by(status='scheduled').first()
            meeting.status = 'completed'
            meeting.summary = '会议纪要内容'
            db.session.commit()

            assert meeting.status == 'completed'
            assert meeting.summary == '会议纪要内容'


class TestActivityModel:
    """Tests for Activity model."""

    def test_create_activity(self, app):
        """Test creating an activity."""
        with app.app_context():
            activity = Activity(
                title='新活动',
                activity_type='志愿服务',
                start_time=datetime(2024, 12, 25, 9, 0),
                end_time=datetime(2024, 12, 25, 12, 0),
                location='社区',
                description='活动描述',
                max_participants=20,
                status='upcoming'
            )
            db.session.add(activity)
            db.session.commit()

            assert activity.id is not None
            assert activity.status == 'upcoming'

    def test_activity_defaults(self, app):
        """Test default values for activity."""
        with app.app_context():
            activity = Activity(
                title='默认测试',
                start_time=datetime.now()
            )
            db.session.add(activity)
            db.session.commit()

            assert activity.status == 'upcoming'


class TestActivityParticipantModel:
    """Tests for ActivityParticipant model."""

    def test_create_participant(self, app, init_database):
        """Test creating an activity participant."""
        with app.app_context():
            activity = Activity.query.first()
            member = PartyMember.query.first()

            participant = ActivityParticipant(
                activity_id=activity.id,
                member_id=member.id,
                attended=False
            )
            db.session.add(participant)
            db.session.commit()

            assert participant.id is not None
            assert participant.signup_time is not None
            assert participant.attended is False

    def test_participant_relationships(self, app, init_database):
        """Test ActivityParticipant relationships."""
        with app.app_context():
            activity = Activity.query.first()
            member = PartyMember.query.first()

            participant = ActivityParticipant(
                activity_id=activity.id,
                member_id=member.id
            )
            db.session.add(participant)
            db.session.commit()

            assert participant.activity is not None
            assert participant.member is not None
            assert len(activity.participants) == 1
