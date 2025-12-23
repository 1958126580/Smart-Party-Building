from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager


@login_manager.user_loader
def load_user(id):
    return User.query.get(int(id))


class User(UserMixin, db.Model):
    """用户表 - 系统登录用户"""
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    name = db.Column(db.String(64), nullable=False)
    role = db.Column(db.String(32), default='member')  # admin, secretary, member
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)

    party_member = db.relationship('PartyMember', backref='user', uselist=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class PartyBranch(db.Model):
    """党支部表"""
    __tablename__ = 'party_branches'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    description = db.Column(db.Text)
    secretary_id = db.Column(db.Integer, db.ForeignKey('party_members.id'))
    established_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    members = db.relationship('PartyMember', backref='branch',
                             foreign_keys='PartyMember.branch_id')


class PartyMember(db.Model):
    """党员信息表"""
    __tablename__ = 'party_members'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    name = db.Column(db.String(64), nullable=False)
    gender = db.Column(db.String(8))
    birth_date = db.Column(db.Date)
    id_card = db.Column(db.String(18), unique=True)
    phone = db.Column(db.String(20))
    email = db.Column(db.String(128))

    # 党员信息
    member_type = db.Column(db.String(32))  # 正式党员、预备党员、入党积极分子、入党申请人
    join_date = db.Column(db.Date)  # 入党日期
    become_formal_date = db.Column(db.Date)  # 转正日期
    branch_id = db.Column(db.Integer, db.ForeignKey('party_branches.id'))

    # 工作信息
    department = db.Column(db.String(128), default='数学与计算机科学系')
    position = db.Column(db.String(64))  # 职务
    title = db.Column(db.String(64))  # 职称

    # 教育信息
    education = db.Column(db.String(32))  # 学历
    degree = db.Column(db.String(32))  # 学位

    status = db.Column(db.String(32), default='active')  # active, transferred, deceased
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系
    fee_records = db.relationship('PartyFee', backref='member', lazy='dynamic')
    study_records = db.relationship('StudyRecord', backref='member', lazy='dynamic')


class PartyFee(db.Model):
    """党费缴纳记录表"""
    __tablename__ = 'party_fees'

    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('party_members.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    fee_month = db.Column(db.String(7), nullable=False)  # 格式: 2024-01
    payment_date = db.Column(db.Date)
    status = db.Column(db.String(16), default='unpaid')  # unpaid, paid
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class News(db.Model):
    """新闻公告表"""
    __tablename__ = 'news'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(32))  # 通知公告、党建动态、学习资料、政策法规
    author_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    is_top = db.Column(db.Boolean, default=False)  # 是否置顶
    views = db.Column(db.Integer, default=0)
    status = db.Column(db.String(16), default='published')  # draft, published
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    author = db.relationship('User', backref='news')


class LearningMaterial(db.Model):
    """学习资料表"""
    __tablename__ = 'learning_materials'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256), nullable=False)
    content = db.Column(db.Text)
    category = db.Column(db.String(64))  # 党章党规、重要讲话、党史学习、专题教育
    material_type = db.Column(db.String(32))  # article, video, document
    source = db.Column(db.String(256))  # 来源
    views = db.Column(db.Integer, default=0)
    is_required = db.Column(db.Boolean, default=False)  # 是否必修
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class StudyRecord(db.Model):
    """学习记录表"""
    __tablename__ = 'study_records'

    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('party_members.id'), nullable=False)
    material_id = db.Column(db.Integer, db.ForeignKey('learning_materials.id'), nullable=False)
    study_date = db.Column(db.DateTime, default=datetime.utcnow)
    duration = db.Column(db.Integer)  # 学习时长(分钟)
    notes = db.Column(db.Text)  # 学习笔记
    completed = db.Column(db.Boolean, default=False)

    material = db.relationship('LearningMaterial', backref='study_records')


class Meeting(db.Model):
    """会议记录表"""
    __tablename__ = 'meetings'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256), nullable=False)
    meeting_type = db.Column(db.String(64))  # 支部大会、支委会、党小组会、党课
    meeting_date = db.Column(db.DateTime, nullable=False)
    location = db.Column(db.String(128))
    host_id = db.Column(db.Integer, db.ForeignKey('party_members.id'))
    content = db.Column(db.Text)  # 会议内容
    summary = db.Column(db.Text)  # 会议纪要
    attendees = db.Column(db.Text)  # 参会人员(JSON格式存储)
    status = db.Column(db.String(16), default='scheduled')  # scheduled, completed, cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    host = db.relationship('PartyMember', backref='hosted_meetings')


class Activity(db.Model):
    """党建活动表"""
    __tablename__ = 'activities'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256), nullable=False)
    activity_type = db.Column(db.String(64))  # 主题党日、志愿服务、参观学习、专题研讨
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime)
    location = db.Column(db.String(128))
    description = db.Column(db.Text)
    organizer_id = db.Column(db.Integer, db.ForeignKey('party_members.id'))
    max_participants = db.Column(db.Integer)
    status = db.Column(db.String(16), default='upcoming')  # upcoming, ongoing, completed, cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    organizer = db.relationship('PartyMember', backref='organized_activities')
    participants = db.relationship('ActivityParticipant', backref='activity')


class ActivityParticipant(db.Model):
    """活动参与者表"""
    __tablename__ = 'activity_participants'

    id = db.Column(db.Integer, primary_key=True)
    activity_id = db.Column(db.Integer, db.ForeignKey('activities.id'), nullable=False)
    member_id = db.Column(db.Integer, db.ForeignKey('party_members.id'), nullable=False)
    signup_time = db.Column(db.DateTime, default=datetime.utcnow)
    attended = db.Column(db.Boolean, default=False)
    notes = db.Column(db.Text)

    member = db.relationship('PartyMember', backref='participations')
