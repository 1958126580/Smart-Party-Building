# -*- coding: utf-8 -*-
"""
Unit tests for application initialization and configuration.
"""

import pytest
from app import create_app, db
from config import Config


class TestConfig:
    """Test configuration class."""
    TESTING = True
    SECRET_KEY = 'test-secret-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class TestAppCreation:
    """Tests for application creation."""

    def test_create_app(self):
        """Test application factory."""
        app = create_app(TestConfig)
        assert app is not None
        assert app.config['TESTING'] is True

    def test_app_has_correct_config(self):
        """Test application has correct configuration."""
        app = create_app(TestConfig)
        assert app.config['SECRET_KEY'] == 'test-secret-key'
        assert 'sqlite' in app.config['SQLALCHEMY_DATABASE_URI']

    def test_database_initialization(self):
        """Test database is initialized."""
        app = create_app(TestConfig)
        with app.app_context():
            # Check that tables exist
            from app.models import User
            assert User.__tablename__ == 'users'

    def test_login_manager_configured(self):
        """Test login manager is configured."""
        app = create_app(TestConfig)
        from flask_login import LoginManager
        assert hasattr(app, 'login_manager')

    def test_blueprint_registered(self):
        """Test main blueprint is registered."""
        app = create_app(TestConfig)
        assert 'main' in app.blueprints


class TestDefaultConfig:
    """Tests for default configuration."""

    def test_default_config_values(self):
        """Test default configuration has expected values."""
        assert Config.APP_NAME == '智慧党建'
        assert Config.DEPARTMENT_NAME == '河套学院数学与计算机科学系'
        assert Config.SQLALCHEMY_TRACK_MODIFICATIONS is False

    def test_secret_key_exists(self):
        """Test secret key is defined."""
        assert Config.SECRET_KEY is not None
        assert len(Config.SECRET_KEY) > 0

    def test_database_uri_defined(self):
        """Test database URI is defined."""
        assert Config.SQLALCHEMY_DATABASE_URI is not None


class TestDatabaseOperations:
    """Tests for database operations."""

    def test_database_create_all(self):
        """Test database tables can be created."""
        app = create_app(TestConfig)
        with app.app_context():
            db.create_all()
            # Verify tables exist by querying
            from app.models import User
            users = User.query.all()
            assert isinstance(users, list)

    def test_database_drop_all(self):
        """Test database tables can be dropped."""
        app = create_app(TestConfig)
        with app.app_context():
            db.create_all()
            db.drop_all()
            # Recreate for other tests
            db.create_all()

    def test_session_commit(self):
        """Test database session commit works."""
        app = create_app(TestConfig)
        with app.app_context():
            db.create_all()
            from app.models import User
            user = User(username='sessiontest', name='Session Test')
            user.set_password('password')
            db.session.add(user)
            db.session.commit()
            assert user.id is not None
