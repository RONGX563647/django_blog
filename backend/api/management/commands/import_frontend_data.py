"""
从 React 前端静态数据导入到 Django 数据库的管理命令
同步前后端数据，确保 API 返回与 React 静态数据一致
"""
from django.core.management.base import BaseCommand
from api.models import (
    UserProfile, Honor, Strength, Project, CarouselProject,
    QuickLink, SkillRadar, SocialLink, RepoLink, TimelineEvent, SiteConfig
)


class Command(BaseCommand):
    help = '从 React 前端静态数据导入到 Django 数据库'

    def handle(self, *args, **options):
        self.stdout.write('开始导入数据...')

        # 1. UserProfile
        if not UserProfile.objects.exists():
            profile = UserProfile.objects.create(
                nickname='RONGX',
                title='全栈开发工程师',
                greeting='你好，我是',
                bio='专注于 Java 后端和 Vue3 前端开发，致力于构建高质量的全栈应用',
                sub_bio='从基础到进阶，记录学习过程中的思考与总结，分享技术见解与实践经验',
                location='福州',
                email='lrx563647@qq.com',
                phone='18876381526',
                school='福建师范大学',
                major='软件工程（本科）',
                education_period='2024.09 - 2028.06',
                courses='数据结构、算法设计、数据库原理、操作系统、计算机网络、软件工程',
                resume_filename='刘荣显-全栈开发工程师.pdf',
            )
            self.stdout.write(f'  创建用户资料: {profile.nickname}')

            # Honors
            honors_data = [
                ('ACM CCPC 省级铜奖', '算法竞赛奖项，展示了扎实的编程基础和问题解决能力'),
                ('蓝桥杯 Java 开发 省级二等奖', 'Java 开发竞赛奖项，展示了 Java 编程能力'),
                ('全国大学生数学建模竞赛 省级一等奖', '数学建模竞赛奖项，展示了数据分析和建模能力'),
            ]
            for i, (title, desc) in enumerate(honors_data):
                Honor.objects.create(profile=profile, title=title, description=desc, order=i)
            self.stdout.write(f'  创建 {len(honors_data)} 条荣誉')

            # Strengths
            strengths_data = [
                'Java基础知识扎实，了解JUC/JVM，熟悉SSM、Spring Boot、Spring Cloud等后端框架',
                '熟悉Vue3生态，掌握Composition API、Pinia状态管理、Vue Router路由等前端技术',
                '掌握MySQL、Redis等数据库技术，了解SQL优化和缓存设计',
                '熟悉Linux操作系统，掌握Docker容器化技术和基本的服务器部署运维技能',
                '具备完整的项目开发经验，能够独立完成从需求分析到部署上线的全流程开发',
            ]
            for i, title in enumerate(strengths_data):
                Strength.objects.create(profile=profile, title=title, description='', order=i)
            self.stdout.write(f'  创建 {len(strengths_data)} 条优势')
        else:
            self.stdout.write('  用户资料已存在，跳过')

        # 2. Projects
        if not Project.objects.exists():
            projects_data = [
                {
                    'name': '福师畅聊',
                    'period': '2025.08-2025.10',
                    'role': '全栈开发工程师',
                    'tech_stack': 'Spring Boot,Netty,Redis,MySQL,MinIO,WebSocket,Vue 3,TypeScript,Vite,Docker,Nginx',
                    'background': '福师畅聊是一款面向高校师生的即时通讯应用，旨在为校园用户提供便捷的沟通工具。项目需求包括支持私聊、群聊、离线消息、文件传输、语音视频通话等功能，同时需要保证系统的高并发性能和稳定性。作为全栈开发工程师，我负责从架构设计到功能实现的全流程开发工作。',
                    'architecture': '项目采用前后端分离架构，后端基于 Spring Boot 框架，使用 Netty 实现高性能的实时消息推送，Redis 作为缓存和消息队列，MySQL 持久化存储用户数据和聊天记录，MinIO 处理文件存储。前端使用 Vue 3 + TypeScript 构建，通过 WebSocket 与后端保持实时连接，实现消息的即时推送和接收。',
                    'features': [
                        '实时消息推送：基于 Netty 长连接和 WebSocket，支持私聊、群聊的实时消息推送',
                        '离线消息处理：用户离线时消息存储到 Redis，上线后自动推送离线消息',
                        '文件传输：支持图片、文档等多种文件类型的上传和下载，使用 MinIO 对象存储',
                        '语音视频通话：集成 WebRTC 实现点对点的语音视频通话功能',
                        '好友管理：支持好友添加、删除、分组管理等功能',
                        '群组功能：支持创建群组、邀请成员、群组消息推送等功能',
                        '消息已读回执：实时显示消息的已读状态',
                        '用户设置：支持个人信息修改、隐私设置、通知设置等功能',
                    ],
                    'responsibilities': [
                        '设计并实现基于 Netty 的实时消息推送系统，支持私聊、群聊、离线消息等核心功能',
                        '开发 RESTful API 接口，实现用户认证、消息管理、好友关系等后端功能',
                        '构建 Vue 3 + TypeScript 前端应用，实现消息列表、聊天界面、用户设置等功能',
                        '集成 WebSocket 实现前后端实时通信，确保消息即时送达',
                        '设计 Redis 缓存策略，优化消息查询性能和系统响应速度',
                        '使用 Docker 容器化部署，配合 Nginx 实现负载均衡和 HTTPS 配置',
                    ],
                    'challenges': [
                        '高并发消息推送性能优化：使用 Netty 的 NIO 模式和线程池优化，结合 Redis 的 Pub/Sub 机制实现消息分发，最终支持 1000+ 并发连接，消息延迟控制在 100ms 以内',
                        '离线消息存储和推送：设计离线消息存储策略，用户离线时消息存储到 Redis Sorted Set，用户上线时通过定时任务批量推送',
                        '前端性能优化：使用 Vue 3 的 Composition API 和响应式系统优化，实现虚拟滚动减少 DOM 操作，最终将页面加载时间优化至 0.8 秒',
                        '消息可靠性保证：实现消息确认机制，确保消息送达率达到 100%',
                    ],
                    'achievements': [
                        '实现了支持 1000+ 并发连接的实时消息系统',
                        '前端页面加载速度优化至 0.8 秒，用户体验显著提升',
                        '系统稳定性达到 99.9%，消息送达率 100%',
                        '代码质量优秀，通过了团队代码审查，获得好评',
                    ],
                },
                {
                    'name': '师大云学',
                    'period': '2025.07-2025.09',
                    'role': '全栈开发工程师',
                    'tech_stack': 'Spring Cloud Alibaba,Spring Boot,MySQL,Redis,RabbitMQ,React,TypeScript,Next.js,Jenkins,Kubernetes',
                    'background': '师大云学是一个面向高校师生的在线教育平台，提供课程学习、在线考试、作业提交、成绩查询等功能。项目需要支持高并发访问，保证系统的稳定性和可扩展性。作为全栈开发工程师，我负责微服务架构设计、后端服务开发、前端应用实现以及 DevOps 流程搭建。',
                    'architecture': '项目采用 Spring Cloud Alibaba 微服务架构，包含用户服务、课程服务、订单服务、支付服务、考试服务等核心微服务。使用 Nacos 作为服务注册中心和配置中心，Sentinel 实现流量控制和熔断降级，RabbitMQ 处理异步消息，Redis 作为缓存层。前端使用 React + TypeScript 构建，通过 RESTful API 与后端服务通信。',
                    'features': [
                        '课程管理：支持课程创建、编辑、发布、下架等全生命周期管理',
                        '在线学习：提供视频播放、课件下载、在线笔记等学习功能',
                        '作业系统：支持作业发布、提交、批改、成绩查询等功能',
                        '在线考试：支持题库管理、试卷生成、在线考试、自动阅卷等功能',
                        '订单支付：集成支付宝、微信支付，支持课程购买和订单管理',
                        '用户中心：支持个人信息管理、学习进度查看、证书下载等功能',
                        '消息通知：支持系统通知、课程提醒、考试提醒等消息推送',
                        '数据分析：提供学习数据统计、课程分析、用户行为分析等功能',
                    ],
                    'responsibilities': [
                        '基于 Spring Cloud Alibaba 设计并实现微服务架构，包括用户、课程、订单等核心服务',
                        '开发 RESTful API 接口，实现课程管理、订单处理、支付集成等功能',
                        '构建 React + TypeScript 前端应用，实现课程展示、购物车、支付流程等功能',
                        '集成 RabbitMQ 实现消息通知系统，确保异步任务的可靠执行',
                        '设计 Redis 缓存策略，优化课程查询和用户数据访问性能',
                        '配置 Jenkins CI/CD 流水线，实现自动化构建和部署',
                    ],
                    'challenges': [
                        '微服务间通信优化：使用 OpenFeign 实现服务间调用，配置合理的超时时间和重试策略，最终将服务间调用成功率提升至 99.9%',
                        '高并发课程查询优化：设计多级缓存策略，最终将课程查询响应时间从 500ms 优化至 50ms',
                        '支付流程可靠性保证：实现支付状态机，确保支付流程的幂等性和最终一致性，最终将支付成功率提升至 99.5%',
                        '前端性能优化：使用 React 的虚拟 DOM 和 memo 优化渲染，最终将首屏加载时间优化至 1.2 秒',
                    ],
                    'achievements': [
                        '实现了日访问量 10 万+ 的高并发在线教育平台',
                        '课程加载速度提升 60%，用户停留时间增加 35%',
                        '微服务架构部署成功，服务可用性达到 99.95%',
                        'CI/CD 流水线搭建完成，部署时间从小时级缩短至分钟级',
                    ],
                },
                {
                    'name': '个人博客系统',
                    'period': '2025.05-2025.06',
                    'role': '全栈开发工程师',
                    'tech_stack': 'Next.js 13,React,TypeScript,Tailwind CSS,MongoDB,Prisma,NextAuth.js,Docker',
                    'background': '个人博客系统是一个用于分享技术文章和项目经验的平台，支持 Markdown 文章编写、代码高亮、图片上传、评论互动等功能。项目需要具备良好的 SEO 优化、快速的页面加载速度和优秀的用户体验。作为全栈开发工程师，我负责从前端架构到后端 API 的全流程开发。',
                    'architecture': '项目采用 Next.js 13 App Router 架构，利用 React Server Components 和 Streaming 实现高性能渲染。后端使用 Next.js API Routes 构建 RESTful 接口，MongoDB 作为数据库，Prisma ORM 实现数据访问层，NextAuth.js 处理用户认证。前端使用 Tailwind CSS 实现响应式设计，支持深色模式和主题切换。',
                    'features': [
                        '文章管理：支持 Markdown 文章的创建、编辑、发布、删除等全生命周期管理',
                        '代码高亮：集成 Prism.js 实现代码语法高亮，支持多种编程语言',
                        '图片上传：支持图片上传和压缩，使用本地存储或云存储服务',
                        '评论系统：支持文章评论、回复、点赞等功能，支持 Markdown 格式',
                        '标签分类：支持文章标签和分类管理，方便内容组织和检索',
                        '搜索功能：支持全文搜索和标签搜索，快速找到相关文章',
                        '用户认证：集成 NextAuth.js 实现用户登录、注册、权限管理等功能',
                        '主题切换：支持浅色模式和深色模式切换，提供更好的阅读体验',
                    ],
                    'responsibilities': [
                        '设计并实现基于 Next.js 13 App Router 的前端架构，优化页面加载性能',
                        '开发 Markdown 编辑器，支持代码高亮、图片上传等功能',
                        '构建后端 API 接口，实现文章管理、评论系统、标签分类等功能',
                        '集成 NextAuth.js 实现用户认证和授权系统',
                        '使用 MongoDB 和 Prisma ORM 实现数据存储和查询',
                        '配置 Docker 容器化部署，确保开发环境一致性',
                    ],
                    'challenges': [
                        'SEO 优化和页面性能：使用 Next.js 13 的 Server Components 和 Streaming 优化页面加载，最终将 LCP 优化至 0.5 秒',
                        'Markdown 编辑器开发：集成 react-markdown 和 remark/rehype 插件实现 Markdown 渲染，使用 CodeMirror 开发编辑器',
                        '图片上传和存储：实现图片上传接口，使用 sharp 库进行图片压缩和格式转换，最终将图片加载速度提升 70%',
                        '评论系统性能优化：实现评论的分页加载和懒加载，最终将评论加载时间优化至 200ms',
                    ],
                    'achievements': [
                        '实现了支持 SEO 优化的个人博客系统，Google 搜索排名前 10',
                        '页面加载速度达到 0.5 秒，Core Web Vitals 全部通过',
                        'Markdown 编辑器用户体验优秀，支持实时预览',
                        '系统安全性良好，通过了基本的安全测试',
                    ],
                },
            ]
            for i, p in enumerate(projects_data):
                Project.objects.create(
                    name=p['name'], period=p['period'], role=p['role'],
                    tech_stack=p['tech_stack'], background=p['background'],
                    architecture=p['architecture'], features=p['features'],
                    responsibilities=p['responsibilities'], challenges=p['challenges'],
                    achievements=p['achievements'], order=i, is_visible=True,
                )
            self.stdout.write(f'  创建 {len(projects_data)} 个项目')

        # 3. CarouselProject
        if not CarouselProject.objects.exists():
            carousel_data = [
                ('企业级后台管理系统', 'Vue3 + Spring Boot + MyBatis Plus', '#3b82f6', 95),
                ('在线教育平台', 'Vue3 + Java + MySQL + Redis', '#8b5cf6', 88),
                ('电商商城系统', 'Vue3 + Spring Cloud + Nacos', '#ec4899', 82),
                ('智能客服系统', 'Vue3 + Java + WebSocket + AI', '#10b981', 75),
                ('数据分析可视化平台', 'Vue3 + Java + ECharts + Kafka', '#f59e0b', 68),
            ]
            for i, (title, desc, color, progress) in enumerate(carousel_data):
                CarouselProject.objects.create(
                    title=title, description=desc, color=color,
                    target_progress=progress, order=i,
                )
            self.stdout.write(f'  创建 {len(carousel_data)} 个轮播项目')

        # 4. QuickLink
        if not QuickLink.objects.exists():
            links_data = [
                ('本地服务器', 'https://117.72.210.10:8888/home'),
                ('面试鸭', 'https://www.mianshiya.com/bank/1787463103423897602'),
                ('小林coding', 'https://xiaolincoding.com/'),
                ('Java笔记', 'https://www.bookstack.cn/books/sdky-java-note'),
                ('LeetCode', 'https://leetcode.cn/studyplan/top-100-liked/'),
            ]
            for i, (name, url) in enumerate(links_data):
                QuickLink.objects.create(name=name, url=url, order=i)
            self.stdout.write(f'  创建 {len(links_data)} 个快捷链接')

        # 5. SkillRadar
        if not SkillRadar.objects.exists():
            skills_data = [
                ('后端技术能力', ['Java', 'Spring Boot', 'MySQL', 'Linux'], [0.95, 0.90, 0.85, 0.80], 'rgba(59, 130, 246, 0.2)', '#3b82f6'),
                ('前端技术能力', ['Vue3', 'JavaScript', 'CSS3', 'HTML5'], [0.95, 0.90, 0.85, 0.80], 'rgba(139, 92, 246, 0.2)', '#8b5cf6'),
            ]
            for i, (title, labels, values, fill, stroke) in enumerate(skills_data):
                SkillRadar.objects.create(
                    title=title, labels=labels, values=values,
                    fill_color=fill, stroke_color=stroke, order=i,
                )
            self.stdout.write(f'  创建 {len(skills_data)} 个技能雷达')

        # 6. SocialLink
        if not SocialLink.objects.exists():
            social_data = [
                ('GitHub', 'https://github.com/RONGX563647', 'github', 'gray'),
                ('LinkedIn', 'https://linkedin.com', 'linkedin', 'blue'),
                ('CSDN', 'https://blog.csdn.net/King_model?type=blogColumn', 'csdn', 'gray'),
            ]
            for i, (name, url, icon, variant) in enumerate(social_data):
                SocialLink.objects.create(name=name, url=url, icon=icon, variant=variant, order=i)
            self.stdout.write(f'  创建 {len(social_data)} 个社交链接')

        # 7. RepoLink
        if not RepoLink.objects.exists():
            repo_data = [
                ('bank', 'https://github.com/RONGX563647/bank'),
                ('chatRoom', 'https://github.com/RONGX563647/NewChatRoom'),
                ('gitee', 'https://gitee.com'),
                ('github', 'https://github.com/RONGX563647'),
            ]
            for key, url in repo_data:
                RepoLink.objects.create(key=key, url=url)
            self.stdout.write(f'  创建 {len(repo_data)} 个仓库链接')

        # 8. TimelineEvent
        if not TimelineEvent.objects.exists():
            main_events = [
                ('2024.09 - 2028.06', '福建师范大学', '软件工程（本科）', '主修课程：数据结构、算法设计、数据库原理、操作系统、计算机网络、软件工程', 'Gitee', 'https://gitee.com'),
                ('2025.08 - 2025.10', '福师畅聊', '全栈开发工程师', '基于Java + Vue3技术栈开发的即时通讯应用', 'Gitee', 'https://gitee.com'),
                ('2025.07 - 2025.09', '师大云学', '全栈开发工程师', '基于Java + Vue3技术栈开发的在线教育平台', 'Gitee', 'https://gitee.com'),
            ]
            for i, (period, title, role, desc, lt, lu) in enumerate(main_events):
                TimelineEvent.objects.create(
                    timeline_type='main', period=period, title=title,
                    role=role, description=desc, link_type=lt, link_url=lu, order=i,
                )
            self.stdout.write(f'  创建 {len(main_events)} 个主时间轴事件')

            tech_events = [
                ('2024.10.1', '洛谷oj', '50题', '', ''),
                ('2024.12.1', 'Leetcode', 'oc100题', '', ''),
                ('2025.6.1', '软件工程实践课项目', '银行管理系统\njava + jdbc + swing', 'GitHub', 'https://github.com/RONGX563647/bank'),
                ('2025.10.1', 'CSDN', '10w浏览量', '', ''),
                ('2025.11.1', '计算机网络实践课项目', '局域网聊天室', 'GitHub', 'https://github.com/RONGX563647/NewChatRoom'),
                ('2025.12.1', '数据库实践课项目', 'CMP管理系统', 'Gitee', 'https://gitee.com'),
                ('2026.1', 'Web应用开发课项目', '简易Mybatis', 'Gitee', 'https://gitee.com'),
            ]
            for i, (period, title, desc, lt, lu) in enumerate(tech_events):
                TimelineEvent.objects.create(
                    timeline_type='tech', period=period, title=title,
                    description=desc, link_type=lt, link_url=lu, order=i,
                )
            self.stdout.write(f'  创建 {len(tech_events)} 个技术发展时间轴事件')

        # 9. SiteConfig
        if not SiteConfig.objects.exists():
            site = SiteConfig.objects.create(
                name='RONGX',
                title='RONGX',
                description='基于 Next.js 15 + TypeScript + Tailwind CSS 构建的个人博客网站，融合了创意设计与技术展示。',
                url='https://nextjs-typescript-mdx-blog.vercel.app',
                locale='zh-CN',
                favicon='/1.png',
                og_image='/og-image.png',
                avatar='/1.png',
                blog_bg_image='https://rongxpicture.oss-cn-beijing.aliyuncs.com/image-20260207210813997.png',
                footer_copyright='RONGX',
                footer_slogan='构建高质量的全栈应用',
                nav_links=[
                    {'label': '首页', 'href': '/'},
                    {'label': '关于', 'href': '/about'},
                    {'label': '项目', 'href': '/portfolio'},
                    {'label': '博客', 'href': '/blog'},
                ],
                giscus_config={
                    'repo': 'RONGX563647/nextjs-mdx-blog',
                    'repoId': 'R_kgDOQ80jjw',
                    'category': 'General',
                    'categoryId': 'DIC_kwDOQ80jj84C1v-M',
                    'lang': 'zh-CN',
                },
                category_videos={
                    '引气・Java 气海初拓': {'bvid': 'BV17F411T7Ao', 'title': '黑马程序员Java零基础视频教程'},
                    '筑基・Web 道途启关': {'bvid': 'BV1yGydYEE3H', 'title': 'AI+JavaWeb开发入门'},
                },
            )
            self.stdout.write(f'  创建网站配置: {site.name}')

        self.stdout.write(self.style.SUCCESS('\n数据导入完成！'))
