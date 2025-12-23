# -*- coding: utf-8 -*-
"""
Pytest configuration and fixtures for Smart Party Building System tests.
Provides test client, database setup, and common test utilities.
"""

import os
import sys
import pytest
from datetime import datetime, date, timedelta

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app, db
from app.models import (
    User, PartyMember, PartyBranch, PartyFee, News,
    LearningMaterial, StudyRecord, Meeting, Activity, ActivityParticipant
)


class TestConfig:
    """Test configuration."""
    TESTING = True
    SECRET_KEY = 'test-secret-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = False
    LOGIN_DISABLED = False


@pytest.fixture(scope='function')
def app():
    """Create and configure a test application instance."""
    application = create_app(TestConfig)

    with application.app_context():
        db.create_all()
        yield application
        db.session.remove()
        db.drop_all()


@pytest.fixture(scope='function')
def client(app):
    """Create a test client for the app."""
    return app.test_client()


@pytest.fixture(scope='function')
def runner(app):
    """Create a test CLI runner for the app."""
    return app.test_cli_runner()


@pytest.fixture(scope='function')
def init_database(app):
    """Initialize the database with test data."""
    with app.app_context():
        # Create admin user
        admin = User(
            username='admin',
            name='管理员',
            role='admin'
        )
        admin.set_password('admin123')
        db.session.add(admin)

        # Create regular user
        user = User(
            username='testuser',
            name='测试用户',
            role='member'
        )
        user.set_password('password123')
        db.session.add(user)

        # Create party branch
        branch = PartyBranch(
            name='教师第一党支部',
            description='测试党支部描述',
            established_date=date(2020, 7, 1)
        )
        db.session.add(branch)
        db.session.commit()

        # Create party member
        member = PartyMember(
            name='张三',
            gender='男',
            member_type='正式党员',
            phone='13800138000',
            email='zhangsan@test.com',
            position='教授',
            education='博士研究生',
            branch_id=branch.id,
            join_date=date(2010, 7, 1),
            user_id=user.id
        )
        db.session.add(member)

        # Create another member without user
        member2 = PartyMember(
            name='李四',
            gender='女',
            member_type='预备党员',
            phone='13900139000',
            branch_id=branch.id,
            join_date=date(2023, 12, 1)
        )
        db.session.add(member2)
        db.session.commit()

        # Create news
        news = News(
            title='测试新闻标题',
            content='这是测试新闻内容，包含详细的信息说明。',
            category='通知公告',
            author_id=admin.id,
            is_top=True,
            status='published'
        )
        db.session.add(news)

        # Create draft news
        draft_news = News(
            title='草稿新闻',
            content='这是草稿内容',
            category='党建动态',
            author_id=admin.id,
            status='draft'
        )
        db.session.add(draft_news)

        # Create learning material
        material = LearningMaterial(
            title='党章学习',
            content='中国共产党章程内容...',
            category='党章党规',
            material_type='article',
            source='中共中央',
            is_required=True
        )
        db.session.add(material)

        # Create meeting
        meeting = Meeting(
            title='支部大会',
            meeting_type='支部大会',
            meeting_date=datetime.now() + timedelta(days=7),
            location='会议室101',
            content='讨论本季度工作计划',
            status='scheduled'
        )
        db.session.add(meeting)

        # Create completed meeting
        completed_meeting = Meeting(
            title='已完成会议',
            meeting_type='党小组会',
            meeting_date=datetime.now() - timedelta(days=7),
            location='会议室102',
            status='completed',
            summary='会议纪要内容'
        )
        db.session.add(completed_meeting)

        # Create activity
        activity = Activity(
            title='主题党日活动',
            activity_type='主题党日',
            start_time=datetime.now() + timedelta(days=14),
            end_time=datetime.now() + timedelta(days=14, hours=3),
            location='党员活动室',
            description='开展主题党日学习活动',
            max_participants=30,
            status='upcoming'
        )
        db.session.add(activity)

        # Create party fee
        current_month = datetime.now().strftime('%Y-%m')
        fee = PartyFee(
            member_id=1,
            amount=10.0,
            fee_month=current_month,
            status='unpaid'
        )
        db.session.add(fee)

        db.session.commit()

        yield db


@pytest.fixture
def admin_client(client, init_database, app):
    """Create a logged-in admin client."""
    with app.app_context():
        client.post('/login', data={
            'username': 'admin',
            'password': 'admin123'
        }, follow_redirects=True)
    return client


@pytest.fixture
def user_client(client, init_database, app):
    """Create a logged-in regular user client."""
    with app.app_context():
        client.post('/login', data={
            'username': 'testuser',
            'password': 'password123'
        }, follow_redirects=True)
    return client


@pytest.fixture
def sample_member_data():
    """Sample party member data for testing."""
    return {
        'name': '王五',
        'gender': '男',
        'phone': '13700137000',
        'email': 'wangwu@test.com',
        'member_type': '入党积极分子',
        'position': '讲师',
        'title': '讲师',
        'education': '硕士研究生',
        'birth_date': '1990-05-15',
        'join_date': '2024-01-01'
    }


@pytest.fixture
def sample_news_data():
    """Sample news data for testing."""
    return {
        'title': '新的通知公告',
        'content': '这是一条重要的通知内容，请全体党员认真阅读。',
        'category': '通知公告',
        'is_top': 'on'
    }


@pytest.fixture
def sample_meeting_data():
    """Sample meeting data for testing."""
    meeting_time = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%dT%H:%M')
    return {
        'title': '新的支部会议',
        'meeting_type': '支委会',
        'meeting_date': meeting_time,
        'location': '会议室201',
        'content': '讨论党员发展工作'
    }


@pytest.fixture
def sample_activity_data():
    """Sample activity data for testing."""
    start_time = (datetime.now() + timedelta(days=14)).strftime('%Y-%m-%dT%H:%M')
    end_time = (datetime.now() + timedelta(days=14, hours=2)).strftime('%Y-%m-%dT%H:%M')
    return {
        'title': '志愿服务活动',
        'activity_type': '志愿服务',
        'start_time': start_time,
        'end_time': end_time,
        'location': '社区服务中心',
        'description': '开展社区志愿服务活动',
        'max_participants': '20'
    }


@pytest.fixture
def sample_branch_data():
    """Sample branch data for testing."""
    return {
        'name': '学生党支部',
        'description': '负责学生党员的组织管理工作',
        'established_date': '2022-09-01'
    }


@pytest.fixture
def sample_material_data():
    """Sample learning material data for testing."""
    return {
        'title': '党史学习教育',
        'content': '学习百年党史，汲取奋进力量...',
        'category': '党史学习',
        'material_type': 'article',
        'source': '学习强国',
        'is_required': 'on'
    }
