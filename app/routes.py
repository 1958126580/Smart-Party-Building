from datetime import datetime, date
from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import (User, PartyMember, PartyBranch, PartyFee, News,
                        LearningMaterial, StudyRecord, Meeting, Activity,
                        ActivityParticipant)

main = Blueprint('main', __name__)


# ==================== 认证相关 ====================

@main.route('/')
def index():
    """首页"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('main.login'))


@main.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            user.last_login = datetime.utcnow()
            db.session.commit()
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page or url_for('main.dashboard'))
        else:
            flash('用户名或密码错误', 'error')

    return render_template('login.html')


@main.route('/logout')
@login_required
def logout():
    """用户登出"""
    logout_user()
    flash('您已成功退出登录', 'success')
    return redirect(url_for('main.login'))


# ==================== 仪表盘 ====================

@main.route('/dashboard')
@login_required
def dashboard():
    """控制面板"""
    # 统计数据
    stats = {
        'total_members': PartyMember.query.filter_by(status='active').count(),
        'formal_members': PartyMember.query.filter_by(member_type='正式党员', status='active').count(),
        'probationary_members': PartyMember.query.filter_by(member_type='预备党员', status='active').count(),
        'activists': PartyMember.query.filter_by(member_type='入党积极分子', status='active').count(),
        'total_branches': PartyBranch.query.count(),
        'upcoming_activities': Activity.query.filter_by(status='upcoming').count(),
        'this_month_meetings': Meeting.query.filter(
            Meeting.meeting_date >= date.today().replace(day=1)
        ).count()
    }

    # 最新新闻
    latest_news = News.query.filter_by(status='published').order_by(
        News.is_top.desc(), News.created_at.desc()
    ).limit(5).all()

    # 近期活动
    upcoming_activities = Activity.query.filter_by(status='upcoming').order_by(
        Activity.start_time
    ).limit(5).all()

    # 近期会议
    upcoming_meetings = Meeting.query.filter(
        Meeting.meeting_date >= datetime.now(),
        Meeting.status == 'scheduled'
    ).order_by(Meeting.meeting_date).limit(5).all()

    return render_template('dashboard.html',
                          stats=stats,
                          latest_news=latest_news,
                          upcoming_activities=upcoming_activities,
                          upcoming_meetings=upcoming_meetings)


# ==================== 党员管理 ====================

@main.route('/members')
@login_required
def members():
    """党员列表"""
    page = request.args.get('page', 1, type=int)
    member_type = request.args.get('type', '')
    search = request.args.get('search', '')

    query = PartyMember.query.filter_by(status='active')

    if member_type:
        query = query.filter_by(member_type=member_type)

    if search:
        query = query.filter(PartyMember.name.contains(search))

    pagination = query.order_by(PartyMember.name).paginate(
        page=page, per_page=15, error_out=False)

    return render_template('members/list.html',
                          members=pagination.items,
                          pagination=pagination,
                          member_type=member_type,
                          search=search)


@main.route('/members/add', methods=['GET', 'POST'])
@login_required
def add_member():
    """添加党员"""
    if request.method == 'POST':
        member = PartyMember(
            name=request.form.get('name'),
            gender=request.form.get('gender'),
            phone=request.form.get('phone'),
            email=request.form.get('email'),
            member_type=request.form.get('member_type'),
            position=request.form.get('position'),
            title=request.form.get('title'),
            education=request.form.get('education'),
            branch_id=request.form.get('branch_id') or None
        )

        join_date = request.form.get('join_date')
        if join_date:
            member.join_date = datetime.strptime(join_date, '%Y-%m-%d').date()

        birth_date = request.form.get('birth_date')
        if birth_date:
            member.birth_date = datetime.strptime(birth_date, '%Y-%m-%d').date()

        db.session.add(member)
        db.session.commit()
        flash('党员信息添加成功', 'success')
        return redirect(url_for('main.members'))

    branches = PartyBranch.query.all()
    return render_template('members/form.html', member=None, branches=branches)


@main.route('/members/<int:id>')
@login_required
def view_member(id):
    """查看党员详情"""
    member = PartyMember.query.get_or_404(id)
    return render_template('members/detail.html', member=member)


@main.route('/members/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_member(id):
    """编辑党员信息"""
    member = PartyMember.query.get_or_404(id)

    if request.method == 'POST':
        member.name = request.form.get('name')
        member.gender = request.form.get('gender')
        member.phone = request.form.get('phone')
        member.email = request.form.get('email')
        member.member_type = request.form.get('member_type')
        member.position = request.form.get('position')
        member.title = request.form.get('title')
        member.education = request.form.get('education')
        member.branch_id = request.form.get('branch_id') or None

        join_date = request.form.get('join_date')
        if join_date:
            member.join_date = datetime.strptime(join_date, '%Y-%m-%d').date()

        birth_date = request.form.get('birth_date')
        if birth_date:
            member.birth_date = datetime.strptime(birth_date, '%Y-%m-%d').date()

        db.session.commit()
        flash('党员信息更新成功', 'success')
        return redirect(url_for('main.view_member', id=id))

    branches = PartyBranch.query.all()
    return render_template('members/form.html', member=member, branches=branches)


@main.route('/members/<int:id>/delete', methods=['POST'])
@login_required
def delete_member(id):
    """删除党员"""
    member = PartyMember.query.get_or_404(id)
    member.status = 'deleted'
    db.session.commit()
    flash('党员信息已删除', 'success')
    return redirect(url_for('main.members'))


# ==================== 党支部管理 ====================

@main.route('/branches')
@login_required
def branches():
    """党支部列表"""
    branches = PartyBranch.query.all()
    return render_template('branches/list.html', branches=branches)


@main.route('/branches/add', methods=['GET', 'POST'])
@login_required
def add_branch():
    """添加党支部"""
    if request.method == 'POST':
        branch = PartyBranch(
            name=request.form.get('name'),
            description=request.form.get('description')
        )

        established_date = request.form.get('established_date')
        if established_date:
            branch.established_date = datetime.strptime(established_date, '%Y-%m-%d').date()

        db.session.add(branch)
        db.session.commit()
        flash('党支部创建成功', 'success')
        return redirect(url_for('main.branches'))

    return render_template('branches/form.html', branch=None)


@main.route('/branches/<int:id>')
@login_required
def view_branch(id):
    """查看党支部详情"""
    branch = PartyBranch.query.get_or_404(id)
    members = PartyMember.query.filter_by(branch_id=id, status='active').all()
    return render_template('branches/detail.html', branch=branch, members=members)


# ==================== 新闻公告 ====================

@main.route('/news')
@login_required
def news():
    """新闻列表"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')

    query = News.query.filter_by(status='published')

    if category:
        query = query.filter_by(category=category)

    pagination = query.order_by(News.is_top.desc(), News.created_at.desc()).paginate(
        page=page, per_page=10, error_out=False)

    return render_template('news/list.html',
                          news_list=pagination.items,
                          pagination=pagination,
                          category=category)


@main.route('/news/<int:id>')
@login_required
def view_news(id):
    """查看新闻详情"""
    news_item = News.query.get_or_404(id)
    news_item.views += 1
    db.session.commit()
    return render_template('news/detail.html', news=news_item)


@main.route('/news/add', methods=['GET', 'POST'])
@login_required
def add_news():
    """发布新闻"""
    if request.method == 'POST':
        news_item = News(
            title=request.form.get('title'),
            content=request.form.get('content'),
            category=request.form.get('category'),
            author_id=current_user.id,
            is_top=request.form.get('is_top') == 'on'
        )
        db.session.add(news_item)
        db.session.commit()
        flash('新闻发布成功', 'success')
        return redirect(url_for('main.news'))

    return render_template('news/form.html', news=None)


@main.route('/news/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_news(id):
    """编辑新闻"""
    news_item = News.query.get_or_404(id)

    if request.method == 'POST':
        news_item.title = request.form.get('title')
        news_item.content = request.form.get('content')
        news_item.category = request.form.get('category')
        news_item.is_top = request.form.get('is_top') == 'on'
        db.session.commit()
        flash('新闻更新成功', 'success')
        return redirect(url_for('main.view_news', id=id))

    return render_template('news/form.html', news=news_item)


# ==================== 学习中心 ====================

@main.route('/learning')
@login_required
def learning():
    """学习资料列表"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')

    query = LearningMaterial.query

    if category:
        query = query.filter_by(category=category)

    pagination = query.order_by(LearningMaterial.is_required.desc(),
                               LearningMaterial.created_at.desc()).paginate(
        page=page, per_page=12, error_out=False)

    return render_template('learning/list.html',
                          materials=pagination.items,
                          pagination=pagination,
                          category=category)


@main.route('/learning/<int:id>')
@login_required
def view_material(id):
    """查看学习资料"""
    material = LearningMaterial.query.get_or_404(id)
    material.views += 1
    db.session.commit()

    # 记录学习
    if current_user.party_member:
        record = StudyRecord.query.filter_by(
            member_id=current_user.party_member.id,
            material_id=id
        ).first()
        if not record:
            record = StudyRecord(
                member_id=current_user.party_member.id,
                material_id=id
            )
            db.session.add(record)
            db.session.commit()

    return render_template('learning/detail.html', material=material)


@main.route('/learning/add', methods=['GET', 'POST'])
@login_required
def add_material():
    """添加学习资料"""
    if request.method == 'POST':
        material = LearningMaterial(
            title=request.form.get('title'),
            content=request.form.get('content'),
            category=request.form.get('category'),
            material_type=request.form.get('material_type'),
            source=request.form.get('source'),
            is_required=request.form.get('is_required') == 'on'
        )
        db.session.add(material)
        db.session.commit()
        flash('学习资料添加成功', 'success')
        return redirect(url_for('main.learning'))

    return render_template('learning/form.html', material=None)


# ==================== 党费管理 ====================

@main.route('/fees')
@login_required
def fees():
    """党费管理"""
    page = request.args.get('page', 1, type=int)
    month = request.args.get('month', datetime.now().strftime('%Y-%m'))
    status = request.args.get('status', '')

    query = PartyFee.query.filter_by(fee_month=month)

    if status:
        query = query.filter_by(status=status)

    pagination = query.order_by(PartyFee.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False)

    # 统计
    total_fees = PartyFee.query.filter_by(fee_month=month).count()
    paid_fees = PartyFee.query.filter_by(fee_month=month, status='paid').count()

    return render_template('fees/list.html',
                          fees=pagination.items,
                          pagination=pagination,
                          month=month,
                          status=status,
                          total_fees=total_fees,
                          paid_fees=paid_fees)


@main.route('/fees/generate', methods=['POST'])
@login_required
def generate_fees():
    """生成当月党费记录"""
    month = request.form.get('month', datetime.now().strftime('%Y-%m'))

    # 获取所有正式党员和预备党员
    members = PartyMember.query.filter(
        PartyMember.member_type.in_(['正式党员', '预备党员']),
        PartyMember.status == 'active'
    ).all()

    count = 0
    for member in members:
        # 检查是否已有记录
        existing = PartyFee.query.filter_by(
            member_id=member.id,
            fee_month=month
        ).first()

        if not existing:
            fee = PartyFee(
                member_id=member.id,
                amount=10.0,  # 默认党费金额
                fee_month=month,
                status='unpaid'
            )
            db.session.add(fee)
            count += 1

    db.session.commit()
    flash(f'成功生成{count}条党费记录', 'success')
    return redirect(url_for('main.fees', month=month))


@main.route('/fees/<int:id>/pay', methods=['POST'])
@login_required
def pay_fee(id):
    """缴纳党费"""
    fee = PartyFee.query.get_or_404(id)
    fee.status = 'paid'
    fee.payment_date = date.today()
    db.session.commit()
    flash('党费缴纳成功', 'success')
    return redirect(url_for('main.fees', month=fee.fee_month))


# ==================== 会议管理 ====================

@main.route('/meetings')
@login_required
def meetings():
    """会议列表"""
    page = request.args.get('page', 1, type=int)
    meeting_type = request.args.get('type', '')

    query = Meeting.query

    if meeting_type:
        query = query.filter_by(meeting_type=meeting_type)

    pagination = query.order_by(Meeting.meeting_date.desc()).paginate(
        page=page, per_page=10, error_out=False)

    return render_template('meetings/list.html',
                          meetings=pagination.items,
                          pagination=pagination,
                          meeting_type=meeting_type)


@main.route('/meetings/add', methods=['GET', 'POST'])
@login_required
def add_meeting():
    """添加会议"""
    if request.method == 'POST':
        meeting = Meeting(
            title=request.form.get('title'),
            meeting_type=request.form.get('meeting_type'),
            location=request.form.get('location'),
            content=request.form.get('content')
        )

        meeting_date = request.form.get('meeting_date')
        if meeting_date:
            meeting.meeting_date = datetime.strptime(meeting_date, '%Y-%m-%dT%H:%M')

        db.session.add(meeting)
        db.session.commit()
        flash('会议创建成功', 'success')
        return redirect(url_for('main.meetings'))

    return render_template('meetings/form.html', meeting=None)


@main.route('/meetings/<int:id>')
@login_required
def view_meeting(id):
    """查看会议详情"""
    meeting = Meeting.query.get_or_404(id)
    return render_template('meetings/detail.html', meeting=meeting)


@main.route('/meetings/<int:id>/complete', methods=['POST'])
@login_required
def complete_meeting(id):
    """完成会议"""
    meeting = Meeting.query.get_or_404(id)
    meeting.status = 'completed'
    meeting.summary = request.form.get('summary', '')
    db.session.commit()
    flash('会议已标记为完成', 'success')
    return redirect(url_for('main.view_meeting', id=id))


# ==================== 活动管理 ====================

@main.route('/activities')
@login_required
def activities():
    """活动列表"""
    page = request.args.get('page', 1, type=int)
    status = request.args.get('status', '')

    query = Activity.query

    if status:
        query = query.filter_by(status=status)

    pagination = query.order_by(Activity.start_time.desc()).paginate(
        page=page, per_page=10, error_out=False)

    return render_template('activities/list.html',
                          activities=pagination.items,
                          pagination=pagination,
                          status=status)


@main.route('/activities/add', methods=['GET', 'POST'])
@login_required
def add_activity():
    """添加活动"""
    if request.method == 'POST':
        activity = Activity(
            title=request.form.get('title'),
            activity_type=request.form.get('activity_type'),
            location=request.form.get('location'),
            description=request.form.get('description'),
            max_participants=request.form.get('max_participants') or None
        )

        start_time = request.form.get('start_time')
        if start_time:
            activity.start_time = datetime.strptime(start_time, '%Y-%m-%dT%H:%M')

        end_time = request.form.get('end_time')
        if end_time:
            activity.end_time = datetime.strptime(end_time, '%Y-%m-%dT%H:%M')

        db.session.add(activity)
        db.session.commit()
        flash('活动创建成功', 'success')
        return redirect(url_for('main.activities'))

    return render_template('activities/form.html', activity=None)


@main.route('/activities/<int:id>')
@login_required
def view_activity(id):
    """查看活动详情"""
    activity = Activity.query.get_or_404(id)
    participants = ActivityParticipant.query.filter_by(activity_id=id).all()
    return render_template('activities/detail.html',
                          activity=activity,
                          participants=participants)


@main.route('/activities/<int:id>/signup', methods=['POST'])
@login_required
def signup_activity(id):
    """报名活动"""
    activity = Activity.query.get_or_404(id)

    if not current_user.party_member:
        flash('只有党员才能报名活动', 'error')
        return redirect(url_for('main.view_activity', id=id))

    # 检查是否已报名
    existing = ActivityParticipant.query.filter_by(
        activity_id=id,
        member_id=current_user.party_member.id
    ).first()

    if existing:
        flash('您已经报名了此活动', 'warning')
    else:
        participant = ActivityParticipant(
            activity_id=id,
            member_id=current_user.party_member.id
        )
        db.session.add(participant)
        db.session.commit()
        flash('报名成功', 'success')

    return redirect(url_for('main.view_activity', id=id))


# ==================== 统计分析 ====================

@main.route('/statistics')
@login_required
def statistics():
    """统计分析"""
    # 党员类型分布
    member_types = db.session.query(
        PartyMember.member_type,
        db.func.count(PartyMember.id)
    ).filter(PartyMember.status == 'active').group_by(PartyMember.member_type).all()

    # 性别分布
    gender_stats = db.session.query(
        PartyMember.gender,
        db.func.count(PartyMember.id)
    ).filter(PartyMember.status == 'active').group_by(PartyMember.gender).all()

    # 学历分布
    education_stats = db.session.query(
        PartyMember.education,
        db.func.count(PartyMember.id)
    ).filter(
        PartyMember.status == 'active',
        PartyMember.education.isnot(None)
    ).group_by(PartyMember.education).all()

    # 党费缴纳统计
    current_month = datetime.now().strftime('%Y-%m')
    fee_stats = {
        'total': PartyFee.query.filter_by(fee_month=current_month).count(),
        'paid': PartyFee.query.filter_by(fee_month=current_month, status='paid').count()
    }

    # 活动统计
    activity_stats = db.session.query(
        Activity.activity_type,
        db.func.count(Activity.id)
    ).group_by(Activity.activity_type).all()

    return render_template('statistics.html',
                          member_types=member_types,
                          gender_stats=gender_stats,
                          education_stats=education_stats,
                          fee_stats=fee_stats,
                          activity_stats=activity_stats)


# ==================== API 接口 ====================

@main.route('/api/dashboard-stats')
@login_required
def api_dashboard_stats():
    """仪表盘统计数据API"""
    stats = {
        'total_members': PartyMember.query.filter_by(status='active').count(),
        'formal_members': PartyMember.query.filter_by(member_type='正式党员', status='active').count(),
        'probationary_members': PartyMember.query.filter_by(member_type='预备党员', status='active').count(),
        'total_branches': PartyBranch.query.count(),
        'upcoming_activities': Activity.query.filter_by(status='upcoming').count()
    }
    return jsonify(stats)
