# -*- coding: utf-8 -*-
"""
Unit tests for route handlers.
Tests all endpoints, authentication, and CRUD operations.
"""

import pytest
from datetime import datetime, date, timedelta
from app import db
from app.models import (
    User, PartyMember, PartyBranch, PartyFee, News,
    LearningMaterial, StudyRecord, Meeting, Activity, ActivityParticipant
)


class TestAuthentication:
    """Tests for authentication routes."""

    def test_index_redirects_to_login(self, client, app):
        """Test that index redirects to login for unauthenticated users."""
        response = client.get('/')
        assert response.status_code == 302
        assert '/login' in response.location

    def test_index_redirects_to_dashboard_when_logged_in(self, admin_client, app):
        """Test that index redirects to dashboard for authenticated users."""
        response = admin_client.get('/')
        assert response.status_code == 302
        assert '/dashboard' in response.location

    def test_login_page_loads(self, client, app):
        """Test that login page loads correctly."""
        response = client.get('/login')
        assert response.status_code == 200
        assert '智慧党建'.encode('utf-8') in response.data

    def test_login_success(self, client, init_database, app):
        """Test successful login."""
        response = client.post('/login', data={
            'username': 'admin',
            'password': 'admin123'
        }, follow_redirects=True)
        assert response.status_code == 200
        assert '工作台'.encode('utf-8') in response.data

    def test_login_failure(self, client, init_database, app):
        """Test failed login with wrong password."""
        response = client.post('/login', data={
            'username': 'admin',
            'password': 'wrongpassword'
        }, follow_redirects=True)
        assert response.status_code == 200
        assert '用户名或密码错误'.encode('utf-8') in response.data

    def test_login_with_next_redirect(self, client, init_database, app):
        """Test login redirects to next parameter."""
        response = client.post('/login?next=/members', data={
            'username': 'admin',
            'password': 'admin123'
        }, follow_redirects=False)
        assert response.status_code == 302
        assert '/members' in response.location

    def test_logout(self, admin_client, app):
        """Test logout functionality."""
        response = admin_client.get('/logout', follow_redirects=True)
        assert response.status_code == 200
        assert '成功退出'.encode('utf-8') in response.data

    def test_protected_route_requires_login(self, client, app):
        """Test that protected routes require login."""
        response = client.get('/dashboard')
        assert response.status_code == 302
        assert '/login' in response.location

    def test_already_logged_in_redirect(self, admin_client, app):
        """Test that logged-in users are redirected from login page."""
        response = admin_client.get('/login')
        assert response.status_code == 302
        assert '/dashboard' in response.location


class TestDashboard:
    """Tests for dashboard route."""

    def test_dashboard_loads(self, admin_client, app):
        """Test that dashboard loads correctly."""
        response = admin_client.get('/dashboard')
        assert response.status_code == 200
        assert '工作台'.encode('utf-8') in response.data

    def test_dashboard_shows_statistics(self, admin_client, app):
        """Test that dashboard shows statistics."""
        response = admin_client.get('/dashboard')
        assert response.status_code == 200
        # Check for stat cards
        assert '党员总数'.encode('utf-8') in response.data


class TestMembersRoutes:
    """Tests for party members routes."""

    def test_members_list(self, admin_client, app):
        """Test members list page."""
        response = admin_client.get('/members')
        assert response.status_code == 200
        assert '党员管理'.encode('utf-8') in response.data
        assert '张三'.encode('utf-8') in response.data

    def test_members_filter_by_type(self, admin_client, app):
        """Test filtering members by type."""
        response = admin_client.get('/members?type=正式党员')
        assert response.status_code == 200
        assert '张三'.encode('utf-8') in response.data

    def test_members_search(self, admin_client, app):
        """Test searching members."""
        response = admin_client.get('/members?search=张')
        assert response.status_code == 200
        assert '张三'.encode('utf-8') in response.data

    def test_add_member_page(self, admin_client, app):
        """Test add member form page."""
        response = admin_client.get('/members/add')
        assert response.status_code == 200
        assert '添加'.encode('utf-8') in response.data

    def test_add_member_success(self, admin_client, app, sample_member_data):
        """Test successfully adding a member."""
        response = admin_client.post('/members/add',
                                     data=sample_member_data,
                                     follow_redirects=True)
        assert response.status_code == 200
        assert '添加成功'.encode('utf-8') in response.data

    def test_add_member_without_dates(self, admin_client, app):
        """Test adding member without optional dates."""
        data = {
            'name': '无日期党员',
            'gender': '男',
            'member_type': '入党申请人'
        }
        response = admin_client.post('/members/add',
                                     data=data,
                                     follow_redirects=True)
        assert response.status_code == 200

    def test_view_member(self, admin_client, app):
        """Test viewing member details."""
        response = admin_client.get('/members/1')
        assert response.status_code == 200
        assert '张三'.encode('utf-8') in response.data

    def test_view_member_not_found(self, admin_client, app):
        """Test viewing non-existent member."""
        response = admin_client.get('/members/9999')
        assert response.status_code == 404

    def test_edit_member_page(self, admin_client, app):
        """Test edit member form page."""
        response = admin_client.get('/members/1/edit')
        assert response.status_code == 200
        assert '张三'.encode('utf-8') in response.data

    def test_edit_member_success(self, admin_client, app):
        """Test successfully editing a member."""
        response = admin_client.post('/members/1/edit', data={
            'name': '张三（已更新）',
            'gender': '男',
            'member_type': '正式党员',
            'phone': '13800138001'
        }, follow_redirects=True)
        assert response.status_code == 200
        assert '更新成功'.encode('utf-8') in response.data

    def test_delete_member(self, admin_client, app):
        """Test deleting a member."""
        response = admin_client.post('/members/1/delete',
                                     follow_redirects=True)
        assert response.status_code == 200
        assert '已删除'.encode('utf-8') in response.data


class TestBranchesRoutes:
    """Tests for party branches routes."""

    def test_branches_list(self, admin_client, app):
        """Test branches list page."""
        response = admin_client.get('/branches')
        assert response.status_code == 200
        assert '组织架构'.encode('utf-8') in response.data

    def test_add_branch_page(self, admin_client, app):
        """Test add branch form page."""
        response = admin_client.get('/branches/add')
        assert response.status_code == 200

    def test_add_branch_success(self, admin_client, app, sample_branch_data):
        """Test successfully adding a branch."""
        response = admin_client.post('/branches/add',
                                     data=sample_branch_data,
                                     follow_redirects=True)
        assert response.status_code == 200
        assert '创建成功'.encode('utf-8') in response.data

    def test_add_branch_without_date(self, admin_client, app):
        """Test adding branch without established date."""
        data = {
            'name': '新党支部',
            'description': '描述'
        }
        response = admin_client.post('/branches/add',
                                     data=data,
                                     follow_redirects=True)
        assert response.status_code == 200

    def test_view_branch(self, admin_client, app):
        """Test viewing branch details."""
        response = admin_client.get('/branches/1')
        assert response.status_code == 200
        assert '教师第一党支部'.encode('utf-8') in response.data

    def test_view_branch_not_found(self, admin_client, app):
        """Test viewing non-existent branch."""
        response = admin_client.get('/branches/9999')
        assert response.status_code == 404


class TestNewsRoutes:
    """Tests for news routes."""

    def test_news_list(self, admin_client, app):
        """Test news list page."""
        response = admin_client.get('/news')
        assert response.status_code == 200
        assert '新闻公告'.encode('utf-8') in response.data

    def test_news_filter_by_category(self, admin_client, app):
        """Test filtering news by category."""
        response = admin_client.get('/news?category=通知公告')
        assert response.status_code == 200

    def test_add_news_page(self, admin_client, app):
        """Test add news form page."""
        response = admin_client.get('/news/add')
        assert response.status_code == 200

    def test_add_news_success(self, admin_client, app, sample_news_data):
        """Test successfully adding news."""
        response = admin_client.post('/news/add',
                                     data=sample_news_data,
                                     follow_redirects=True)
        assert response.status_code == 200
        assert '发布成功'.encode('utf-8') in response.data

    def test_view_news(self, admin_client, app):
        """Test viewing news details."""
        with app.app_context():
            news = News.query.filter_by(status='published').first()
            response = admin_client.get(f'/news/{news.id}')
            assert response.status_code == 200

    def test_view_news_increments_views(self, admin_client, app):
        """Test that viewing news increments view count."""
        with app.app_context():
            news = News.query.filter_by(status='published').first()
            original_views = news.views

        response = admin_client.get(f'/news/{news.id}')
        assert response.status_code == 200

        with app.app_context():
            news = News.query.filter_by(status='published').first()
            assert news.views == original_views + 1

    def test_edit_news_page(self, admin_client, app):
        """Test edit news form page."""
        with app.app_context():
            news = News.query.first()
            response = admin_client.get(f'/news/{news.id}/edit')
            assert response.status_code == 200

    def test_edit_news_success(self, admin_client, app):
        """Test successfully editing news."""
        with app.app_context():
            news = News.query.first()
            response = admin_client.post(f'/news/{news.id}/edit', data={
                'title': '更新后的标题',
                'content': '更新后的内容',
                'category': '党建动态'
            }, follow_redirects=True)
            assert response.status_code == 200
            assert '更新成功'.encode('utf-8') in response.data


class TestLearningRoutes:
    """Tests for learning center routes."""

    def test_learning_list(self, admin_client, app):
        """Test learning materials list page."""
        response = admin_client.get('/learning')
        assert response.status_code == 200
        assert '学习中心'.encode('utf-8') in response.data

    def test_learning_filter_by_category(self, admin_client, app):
        """Test filtering materials by category."""
        response = admin_client.get('/learning?category=党章党规')
        assert response.status_code == 200

    def test_add_material_page(self, admin_client, app):
        """Test add material form page."""
        response = admin_client.get('/learning/add')
        assert response.status_code == 200

    def test_add_material_success(self, admin_client, app, sample_material_data):
        """Test successfully adding material."""
        response = admin_client.post('/learning/add',
                                     data=sample_material_data,
                                     follow_redirects=True)
        assert response.status_code == 200
        assert '添加成功'.encode('utf-8') in response.data

    def test_view_material(self, admin_client, app):
        """Test viewing material details."""
        with app.app_context():
            material = LearningMaterial.query.first()
            response = admin_client.get(f'/learning/{material.id}')
            assert response.status_code == 200

    def test_view_material_creates_study_record(self, user_client, app):
        """Test that viewing material creates study record for party member."""
        with app.app_context():
            material = LearningMaterial.query.first()
            response = user_client.get(f'/learning/{material.id}')
            assert response.status_code == 200

            # Check study record was created
            user = User.query.filter_by(username='testuser').first()
            if user.party_member:
                record = StudyRecord.query.filter_by(
                    member_id=user.party_member.id,
                    material_id=material.id
                ).first()
                assert record is not None


class TestFeesRoutes:
    """Tests for party fees routes."""

    def test_fees_list(self, admin_client, app):
        """Test fees list page."""
        response = admin_client.get('/fees')
        assert response.status_code == 200
        assert '党费管理'.encode('utf-8') in response.data

    def test_fees_filter_by_month(self, admin_client, app):
        """Test filtering fees by month."""
        response = admin_client.get('/fees?month=2024-01')
        assert response.status_code == 200

    def test_fees_filter_by_status(self, admin_client, app):
        """Test filtering fees by status."""
        response = admin_client.get('/fees?status=unpaid')
        assert response.status_code == 200

    def test_generate_fees(self, admin_client, app):
        """Test generating fees for a month."""
        response = admin_client.post('/fees/generate',
                                     data={'month': '2024-06'},
                                     follow_redirects=True)
        assert response.status_code == 200
        assert '生成'.encode('utf-8') in response.data

    def test_pay_fee(self, admin_client, app):
        """Test paying a fee."""
        with app.app_context():
            fee = PartyFee.query.filter_by(status='unpaid').first()
            if fee:
                response = admin_client.post(f'/fees/{fee.id}/pay',
                                             follow_redirects=True)
                assert response.status_code == 200
                assert '缴纳成功'.encode('utf-8') in response.data


class TestMeetingsRoutes:
    """Tests for meetings routes."""

    def test_meetings_list(self, admin_client, app):
        """Test meetings list page."""
        response = admin_client.get('/meetings')
        assert response.status_code == 200
        assert '会议管理'.encode('utf-8') in response.data

    def test_meetings_filter_by_type(self, admin_client, app):
        """Test filtering meetings by type."""
        response = admin_client.get('/meetings?type=支部大会')
        assert response.status_code == 200

    def test_add_meeting_page(self, admin_client, app):
        """Test add meeting form page."""
        response = admin_client.get('/meetings/add')
        assert response.status_code == 200

    def test_add_meeting_success(self, admin_client, app, sample_meeting_data):
        """Test successfully adding a meeting."""
        response = admin_client.post('/meetings/add',
                                     data=sample_meeting_data,
                                     follow_redirects=True)
        assert response.status_code == 200
        assert '创建成功'.encode('utf-8') in response.data

    def test_view_meeting(self, admin_client, app):
        """Test viewing meeting details."""
        with app.app_context():
            meeting = Meeting.query.first()
            response = admin_client.get(f'/meetings/{meeting.id}')
            assert response.status_code == 200

    def test_complete_meeting(self, admin_client, app):
        """Test completing a meeting."""
        with app.app_context():
            meeting = Meeting.query.filter_by(status='scheduled').first()
            response = admin_client.post(f'/meetings/{meeting.id}/complete',
                                         data={'summary': '会议纪要'},
                                         follow_redirects=True)
            assert response.status_code == 200
            assert '完成'.encode('utf-8') in response.data


class TestActivitiesRoutes:
    """Tests for activities routes."""

    def test_activities_list(self, admin_client, app):
        """Test activities list page."""
        response = admin_client.get('/activities')
        assert response.status_code == 200
        assert '党建活动'.encode('utf-8') in response.data

    def test_activities_filter_by_status(self, admin_client, app):
        """Test filtering activities by status."""
        response = admin_client.get('/activities?status=upcoming')
        assert response.status_code == 200

    def test_add_activity_page(self, admin_client, app):
        """Test add activity form page."""
        response = admin_client.get('/activities/add')
        assert response.status_code == 200

    def test_add_activity_success(self, admin_client, app, sample_activity_data):
        """Test successfully adding an activity."""
        response = admin_client.post('/activities/add',
                                     data=sample_activity_data,
                                     follow_redirects=True)
        assert response.status_code == 200
        assert '创建成功'.encode('utf-8') in response.data

    def test_add_activity_without_end_time(self, admin_client, app):
        """Test adding activity without end time."""
        start_time = (datetime.now() + timedelta(days=7)).strftime('%Y-%m-%dT%H:%M')
        data = {
            'title': '无结束时间活动',
            'activity_type': '志愿服务',
            'start_time': start_time,
            'location': '社区'
        }
        response = admin_client.post('/activities/add',
                                     data=data,
                                     follow_redirects=True)
        assert response.status_code == 200

    def test_view_activity(self, admin_client, app):
        """Test viewing activity details."""
        with app.app_context():
            activity = Activity.query.first()
            response = admin_client.get(f'/activities/{activity.id}')
            assert response.status_code == 200

    def test_signup_activity_without_party_member(self, admin_client, app):
        """Test activity signup without party member profile."""
        with app.app_context():
            activity = Activity.query.first()
            response = admin_client.post(f'/activities/{activity.id}/signup',
                                         follow_redirects=True)
            assert response.status_code == 200
            assert '只有党员'.encode('utf-8') in response.data

    def test_signup_activity_success(self, user_client, app):
        """Test successful activity signup."""
        with app.app_context():
            activity = Activity.query.first()
            response = user_client.post(f'/activities/{activity.id}/signup',
                                        follow_redirects=True)
            assert response.status_code == 200
            assert '报名成功'.encode('utf-8') in response.data

    def test_signup_activity_duplicate(self, user_client, app):
        """Test duplicate activity signup."""
        with app.app_context():
            activity = Activity.query.first()
            # First signup
            user_client.post(f'/activities/{activity.id}/signup',
                             follow_redirects=True)
            # Duplicate signup
            response = user_client.post(f'/activities/{activity.id}/signup',
                                        follow_redirects=True)
            assert response.status_code == 200
            assert '已经报名'.encode('utf-8') in response.data


class TestStatisticsRoutes:
    """Tests for statistics routes."""

    def test_statistics_page(self, admin_client, app):
        """Test statistics page loads."""
        response = admin_client.get('/statistics')
        assert response.status_code == 200
        assert '统计分析'.encode('utf-8') in response.data


class TestAPIRoutes:
    """Tests for API routes."""

    def test_dashboard_stats_api(self, admin_client, app):
        """Test dashboard stats API."""
        response = admin_client.get('/api/dashboard-stats')
        assert response.status_code == 200
        data = response.get_json()
        assert 'total_members' in data
        assert 'formal_members' in data
        assert 'total_branches' in data

    def test_api_requires_login(self, client, app):
        """Test that API requires login."""
        response = client.get('/api/dashboard-stats')
        assert response.status_code == 302
