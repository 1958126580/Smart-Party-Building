import os

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'smart-party-building-secret-key-2024'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'party_building.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Application settings
    APP_NAME = '智慧党建'
    DEPARTMENT_NAME = '河套学院数学与计算机科学系'
