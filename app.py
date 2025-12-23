#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智慧党建系统 - 河套学院数学与计算机科学系
Smart Party Building System for Department of Mathematics and Computer Science, Hetao College
"""

from app import create_app, db
from app.models import User, PartyMember, PartyBranch, News, LearningMaterial

app = create_app()


def init_database():
    """初始化数据库，创建默认数据"""
    with app.app_context():
        db.create_all()

        # 检查是否已有管理员用户
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            # 创建管理员用户
            admin = User(
                username='admin',
                name='系统管理员',
                role='admin'
            )
            admin.set_password('admin123')
            db.session.add(admin)

            # 创建测试用户
            test_user = User(
                username='zhangsan',
                name='张三',
                role='member'
            )
            test_user.set_password('123456')
            db.session.add(test_user)

            db.session.commit()
            print('默认用户创建成功！')
            print('管理员账号: admin / admin123')
            print('测试账号: zhangsan / 123456')

        # 创建默认党支部
        if PartyBranch.query.count() == 0:
            branches = [
                PartyBranch(name='教师第一党支部', description='负责数学系教师党员的组织生活和管理工作'),
                PartyBranch(name='教师第二党支部', description='负责计算机系教师党员的组织生活和管理工作'),
                PartyBranch(name='学生党支部', description='负责在校学生党员的组织生活和管理工作'),
            ]
            db.session.add_all(branches)
            db.session.commit()
            print('默认党支部创建成功！')

        # 创建示例党员
        if PartyMember.query.count() == 0:
            from datetime import date
            branch1 = PartyBranch.query.first()

            members = [
                PartyMember(
                    name='李明',
                    gender='男',
                    member_type='正式党员',
                    position='教授',
                    title='教授',
                    education='博士研究生',
                    branch_id=branch1.id,
                    join_date=date(2005, 7, 1),
                    phone='13800138001'
                ),
                PartyMember(
                    name='王芳',
                    gender='女',
                    member_type='正式党员',
                    position='副教授',
                    title='副教授',
                    education='硕士研究生',
                    branch_id=branch1.id,
                    join_date=date(2010, 6, 28),
                    phone='13800138002'
                ),
                PartyMember(
                    name='刘强',
                    gender='男',
                    member_type='预备党员',
                    position='讲师',
                    education='硕士研究生',
                    branch_id=branch1.id,
                    join_date=date(2023, 12, 15),
                    phone='13800138003'
                ),
                PartyMember(
                    name='陈静',
                    gender='女',
                    member_type='入党积极分子',
                    position='助教',
                    education='本科',
                    branch_id=branch1.id,
                    phone='13800138004'
                ),
            ]
            db.session.add_all(members)
            db.session.commit()
            print('示例党员创建成功！')

        # 创建示例新闻
        if News.query.count() == 0:
            admin = User.query.filter_by(username='admin').first()
            news_list = [
                News(
                    title='关于开展"学习贯彻习近平新时代中国特色社会主义思想"主题教育的通知',
                    content='''各党支部：

根据上级党委要求，现就开展"学习贯彻习近平新时代中国特色社会主义思想"主题教育活动通知如下：

一、指导思想
以习近平新时代中国特色社会主义思想为指导，深入学习贯彻党的二十大精神。

二、主要任务
1. 认真学习《习近平著作选读》
2. 深入开展调查研究
3. 检视整改突出问题

三、时间安排
即日起至学期末

请各支部认真组织，确保主题教育取得实效。

河套学院数学与计算机科学系党委
2024年1月''',
                    category='通知公告',
                    author_id=admin.id,
                    is_top=True
                ),
                News(
                    title='我系召开2024年度党建工作会议',
                    content='''1月15日下午，数学与计算机科学系在会议室召开2024年度党建工作会议。系党委书记主持会议，全体党员参加。

会议总结了2023年党建工作成绩，部署了2024年党建工作重点任务，强调要持续加强党的建设，推动系部各项工作高质量发展。''',
                    category='党建动态',
                    author_id=admin.id
                ),
                News(
                    title='党章学习：中国共产党的性质和宗旨',
                    content='''中国共产党是中国工人阶级的先锋队，同时是中国人民和中华民族的先锋队，是中国特色社会主义事业的领导核心，代表中国先进生产力的发展要求，代表中国先进文化的前进方向，代表中国最广大人民的根本利益。

党的最高理想和最终目标是实现共产主义。

中国共产党以马克思列宁主义、毛泽东思想、邓小平理论、"三个代表"重要思想、科学发展观、习近平新时代中国特色社会主义思想作为自己的行动指南。''',
                    category='学习资料',
                    author_id=admin.id
                ),
            ]
            db.session.add_all(news_list)
            db.session.commit()
            print('示例新闻创建成功！')

        # 创建示例学习资料
        if LearningMaterial.query.count() == 0:
            materials = [
                LearningMaterial(
                    title='中国共产党章程',
                    content='''中国共产党是中国工人阶级的先锋队，同时是中国人民和中华民族的先锋队，是中国特色社会主义事业的领导核心...

总纲

中国共产党是中国工人阶级的先锋队，同时是中国人民和中华民族的先锋队，是中国特色社会主义事业的领导核心，代表中国先进生产力的发展要求，代表中国先进文化的前进方向，代表中国最广大人民的根本利益。党的最高理想和最终目标是实现共产主义。''',
                    category='党章党规',
                    material_type='article',
                    is_required=True,
                    source='中国共产党第二十次全国代表大会'
                ),
                LearningMaterial(
                    title='习近平新时代中国特色社会主义思想学习纲要',
                    content='''习近平新时代中国特色社会主义思想是当代中国马克思主义、二十一世纪马克思主义，是中华文化和中国精神的时代精华...''',
                    category='重要讲话',
                    material_type='article',
                    is_required=True,
                    source='中共中央宣传部'
                ),
                LearningMaterial(
                    title='中国共产党简史',
                    content='''中国共产党的创建和投身大革命的洪流

1921年7月23日，中国共产党第一次全国代表大会在上海法租界望志路106号（今兴业路76号）开幕...''',
                    category='党史学习',
                    material_type='article',
                    source='中共中央党史和文献研究院'
                ),
            ]
            db.session.add_all(materials)
            db.session.commit()
            print('示例学习资料创建成功！')

        print('数据库初始化完成！')


if __name__ == '__main__':
    init_database()
    print('\n' + '='*50)
    print('智慧党建系统启动中...')
    print('河套学院数学与计算机科学系')
    print('='*50)
    print('\n访问地址: http://127.0.0.1:5000')
    print('管理员登录: admin / admin123')
    print('\n')
    app.run(debug=True, host='0.0.0.0', port=5000)
