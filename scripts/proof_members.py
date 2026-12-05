"""Account forms and transactional membership changes."""
import html
import hmac
import re
import secrets
import unicodedata
import json
from datetime import datetime, timedelta, timezone


class AccessDenied(ValueError):
    pass


def identity(c, uid):
    return c.execute("SELECT u.id,u.name,u.active,COALESCE(a.level,'user') AS level "
                     "FROM users u LEFT JOIN account_access a ON a.user_id=u.id WHERE u.id=?", (uid,)).fetchone()


def admin(c, uid):
    member = identity(c, uid)
    if not member or not member['active'] or member['level'] != 'admin':
        raise AccessDenied('需要管理员权限。')


def pending_count(c):
    return c.execute("SELECT COUNT(*) AS n FROM account_access WHERE level='pending'").fetchone()['n']


def display_name(fields):
    name = fields.get('name','').strip()
    if not 1 <= len(name) <= 64 or any(unicodedata.category(ch).startswith('C') for ch in name):
        raise ValueError('用户名须为 1–64 个可显示字符。')
    return name


def credentials(fields, hash_password):
    password = fields.get('password','')
    if not 8 <= len(password) <= 20 or password != fields.get('repeat'):
        raise ValueError('请输入相同的两次新密码，长度为 8–20 个字符。')
    salt = secrets.token_bytes(16)
    return salt, hash_password(password, salt)


def change(db, path, fields, token, hash_password):
    # Expensive derivation happens outside the global database write lock.
    new = None
    if path == '/register' or path == '/profile' and (fields.get('password') or fields.get('repeat')) or path == '/admin' and fields.get('action') == 'reset':
        new = credentials(fields, hash_password)
    if path == '/profile':
        with db.connect() as c:
            who = db.session_user(c, token)
            if not who:
                raise AccessDenied('请重新登录。')
            secret = c.execute('SELECT salt,verifier FROM users WHERE id=?',(who['id'],)).fetchone()
        if not hmac.compare_digest(hash_password(fields.get('current',''),secret['salt']),secret['verifier']):
            raise ValueError('当前密码有误。')
    with db.connect(write=True) as c:
        if path == '/register':
            uid = fields.get('id','')
            if not re.fullmatch('[a-z0-9_]{1,64}', uid):
                raise ValueError('ID 限用小写英文字母、数字、下划线，长度为 1–64。')
            name = display_name(fields)
            if identity(c,uid):
                raise ValueError('该 ID 无法注册。')
            if pending_count(c) >= 200:
                raise ValueError('待审批申请已满，请稍后再试。')
            c.execute('INSERT INTO users(id,name,salt,verifier,active) VALUES(?,?,?,?,0)',(uid,name,*new))
            c.execute('INSERT INTO account_access VALUES(?,?)',(uid,'pending'))
            return
        actor = db.session_user(c,token)
        if not actor:
            raise AccessDenied('登录已失效。')
        if path == '/profile':
            uid = actor['id']
            c.execute('UPDATE users SET name=? WHERE id=?',(display_name(fields),uid))
        else:
            admin(c,actor['id'])
            uid = fields.get('id','')
            member = identity(c,uid)
            if uid == actor['id'] or not member:
                raise ValueError('请选择其他有效账户。')
            if not c.execute('SELECT 1 FROM users WHERE id=? AND salt IS NOT NULL',(uid,)).fetchone():
                raise ValueError('该账户仅用于历史署名。')
            if fields.get('state') != state(member):
                raise ValueError('账户状态已更改，请刷新后核对。')
            action = fields.get('action')
            if action == 'authorize':
                level = fields.get('level')
                if level not in ('user','admin'):
                    raise ValueError('请选择有效权限。')
                if c.execute('SELECT level FROM account_access WHERE user_id=?',(uid,)).fetchone():
                    c.execute('UPDATE account_access SET level=? WHERE user_id=?',(level,uid))
                else:
                    c.execute('INSERT INTO account_access VALUES(?,?)',(uid,level))
                c.execute('UPDATE users SET active=1 WHERE id=?',(uid,))
            elif action == 'disable':
                c.execute('UPDATE users SET active=0 WHERE id=?',(uid,))
                c.execute("UPDATE account_access SET level='user' WHERE user_id=? AND level='pending'",(uid,))
            elif action != 'reset':
                raise ValueError('未知操作。')
        if new:
            c.execute('UPDATE users SET salt=?,verifier=? WHERE id=?',(*new,uid))
        if new or path == '/admin':
            c.execute('DELETE FROM sessions WHERE user_id=?',(uid,))


def state(member):
    return f"{member['level']}/{member['active']}"


def esc(value):
    return html.escape(str(value),quote=True)


def input_field(title,key,attrs):
    return f'<label>{title}<input name="{key}" {attrs}></label>'


def _contribution_chart(days, daily_counts, names):
    active_users = [
        (uid, sum(len(daily_counts.get(uid, {}).get(d, {})) for d in days),
         sum(sum(daily_counts.get(uid, {}).get(d, {}).values()) for d in days))
        for uid in names
    ]
    active_users = [item for item in active_users if item[1] > 0]
    active_users.sort(key=lambda item: (-item[1], -item[2], item[0]))
    if not active_users:
        return '<h2>近 7 日每日趋势</h2><p class="chart-empty">近 7 日暂无共享人工确认记录。</p>'

    palette = ('#2a7f62', '#c96a2b', '#3b6fb6', '#9c4a8c', '#b8860b', '#2c8c99', '#c44d58', '#6b7c32')
    series = []
    max_val = 0
    for idx, (uid, total_cells, _) in enumerate(active_users):
        color = palette[idx % len(palette)]
        pts = []
        for d in days:
            day_map = daily_counts.get(uid, {}).get(d, {})
            cells = len(day_map)
            events = sum(day_map.values())
            if cells > max_val:
                max_val = cells
            pts.append((d, cells, events))
        series.append((uid, names[uid], total_cells, color, pts))

    if max_val <= 4:
        y_top = 4
        y_step = 1
    else:
        raw_step = max_val / 4
        mag = 10 ** (len(str(int(raw_step))) - 1) if raw_step >= 1 else 1
        for mult in (1, 2, 2.5, 5, 10):
            cand = int(mag * mult)
            if cand >= raw_step and cand > 0:
                y_step = cand
                break
        else:
            y_step = max(1, int(raw_step) + 1)
        y_top = y_step * 4

    w, h = 580, 240
    left, right, top, bottom = 46, 18, 16, 34
    plot_w = w - left - right
    plot_h = h - top - bottom
    xs = [left + (plot_w * i / max(1, len(days) - 1)) for i in range(len(days))]

    def y_pos(val):
        return top + plot_h - (plot_h * val / y_top)

    svg = [f'<svg class="contrib-chart" viewBox="0 0 {w} {h}" tabindex="0" role="img" '
           'aria-label="近 7 日各用户每日确认格数（北京时间）。可点击图表或用左右方向键选择日期。">',
           f'<rect width="{w}" height="{h}" fill="transparent"/>']
    for i in range(5):
        v = y_step * i
        y = y_pos(v)
        svg.append(f'<line class="chart-grid" x1="{left}" y1="{y:.1f}" x2="{w - right}" y2="{y:.1f}"/>')
        svg.append(f'<text class="chart-axis" x="{left - 8}" y="{y + 4:.1f}" text-anchor="end">{v:,}</text>')

    for x, d in zip(xs, days):
        svg.append(f'<text class="chart-axis" x="{x:.1f}" y="{h - 10}" text-anchor="middle">{d.strftime("%m-%d")}</text>')

    svg.append(f'<line class="chart-guide" x1="0" y1="{top}" x2="0" y2="{top + plot_h}" hidden/>')

    for uid, uname, _, color, pts in series:
        coords = ' '.join(f'{x:.1f},{y_pos(c):.1f}' for x, (_, c, _) in zip(xs, pts))
        svg.append(f'<polyline class="chart-line" fill="none" stroke="{color}" points="{coords}"/>')
        for x, (_, c, _) in zip(xs, pts):
            y = y_pos(c)
            svg.append(
                f'<circle class="chart-dot" cx="{x:.1f}" cy="{y:.1f}" r="3.8" fill="{color}"/>'
            )
    svg.append('</svg>')

    day_payload = []
    for i, d in enumerate(days):
        active = []
        for uid, uname, _, color, pts in series:
            _, c, ev = pts[i]
            if c > 0:
                active.append((c, ev, uid, uname, color))
        active.sort(key=lambda item: (-item[0], -item[1], item[2]))
        day_payload.append({
            'date': d.isoformat(),
            'x': round(xs[i], 1),
            'totalCells': len({rid for uid in names for rid in daily_counts.get(uid, {}).get(d, {})}),
            'totalEvents': sum(ev for _, ev, _, _, _ in active),
            'items': [
                {'name': uname, 'color': color, 'cells': c, 'events': ev}
                for c, ev, _, uname, color in active
            ],
        })
    chart_json = json.dumps({'width': w, 'days': day_payload}, ensure_ascii=False, separators=(',', ':'))

    legend_items = ''.join(
        f'<li><span class="legend-swatch" style="background:{color}"></span>'
        f'{esc(uname)}<small>{total_cells:,} 格</small></li>'
        for _, uname, total_cells, color, _ in series
    )
    return (
        '<h2>近 7 日每日趋势</h2>'
        f'<div class="chart-wrap" data-chart="{esc(chart_json)}">'
        + ''.join(svg)
        + '<div class="chart-tooltip" role="status" aria-atomic="true" hidden></div>'
        + f'<ul class="chart-legend">{legend_items}</ul></div>'
    )

def contribution_table(connection, now=None):
    local_zone = timezone(timedelta(hours=8))
    today = (now or datetime.now(local_zone)).astimezone(local_zone).date()
    week_start = today - timedelta(days=6)
    days = [week_start + timedelta(days=offset) for offset in range(7)]
    rows = connection.execute(
        "SELECT u.id,u.name,e.record_id,json_extract(e.payload,'$.timestamp') AS stamp "
        "FROM users u LEFT JOIN account_access a ON a.user_id=u.id "
        "LEFT JOIN review_events e ON e.user_id=u.id AND e.shared=1 "
        "WHERE COALESCE(a.level,'user') <> 'pending'")
    names = {}
    periods = [{}, {}, {}]
    daily_counts = {}
    for row in rows:
        uid, rid = row['id'], row['record_id']
        names[uid] = row['name']
        if rid is None:
            continue
        stamp = row['stamp']
        # MySQL returns a JSON string literal; SQLite returns its text value.
        if isinstance(stamp, str) and stamp.startswith('"'):
            stamp = json.loads(stamp)
        try:
            instant = datetime.fromisoformat(stamp.replace('Z', '+00:00')) if isinstance(stamp, str) else None
            day = instant.astimezone(local_zone).date() if instant and instant.tzinfo else None
        except ValueError:
            day = None
        if day and week_start <= day <= today:
            day_cells = daily_counts.setdefault(uid, {}).setdefault(day, {})
            day_cells[rid] = day_cells.get(rid, 0) + 1
        for counts, include in zip(periods, (day == today, day and week_start <= day <= today, True)):
            if include:
                cells = counts.setdefault(uid, {})
                cells[rid] = cells.get(rid, 0) + 1

    tables = []
    for title, counts in zip(('今日贡献', '近 7 日贡献', '累计贡献'), periods):
        stats = [(uid, len(counts.get(uid, {})), sum(counts.get(uid, {}).values())) for uid in names]
        stats.sort(key=lambda item: (-item[1], -item[2], item[0]))
        body = ''.join(f"<tr><th scope='row'>{esc(names[uid])}<small>{esc(uid)}</small></th>"
                       f"<td>{cells:,}</td><td>{events:,}</td></tr>" for uid, cells, events in stats)
        total_cells = len({rid for cells in counts.values() for rid in cells})
        total_events = sum(events for _, _, events in stats)
        tables.append(f'<section><h2>{title}</h2><table class="contributions"><thead><tr><th scope="col">用户</th>'
                      '<th scope="col">确认格数</th><th scope="col">确认次数</th></tr></thead>'
                      f'<tbody>{body}</tbody><tfoot><tr><th scope="row">全体用户</th>'
                      f'<td>{total_cells:,}</td><td>{total_events:,}</td></tr></tfoot></table></section>')
    chart = _contribution_chart(days, daily_counts, names)
    return ('<div class="contribution-content"><p>按北京时间统计共享人工确认。近 7 日含今天及前 6 天。'
            '同一格重复确认按格去重，确认次数逐次累计。全体用户的格数也跨账号去重。</p>'
            + '<section>' + chart + '</section>' + ''.join(tables) + '</div>')

def render(path, prefix, db, token, message=''):
    prefix=esc(prefix)
    extra_script=f'<script src="{prefix}/contributions.js" defer></script>' if path=='/contributions' else ''
    new_password=input_field('新密码（8–20 个字符）','password','type="password" pattern=".{8,20}" autocomplete="new-password"')
    repeat=input_field('再次输入新密码','repeat','type="password" pattern=".{8,20}" autocomplete="new-password"')
    def name_input(name):
        return input_field('用户名','name',f'required maxlength="64" value="{esc(name)}" autocomplete="nickname"')
    def form(content,button):
        return f'<form method="post" action="{prefix}{path}">{content}<button>{button}</button></form>'
    if path=='/register':
        title='申请注册'
        content='<p>提交后由管理员审批，获准后可使用 ID 登录。</p>'+form(
            input_field('账户 ID','id','required pattern="[a-z0-9_]{1,64}" maxlength="64" autocomplete="username" aria-describedby="id-help"')+
            '<small id="id-help">1–64 位，仅限小写英文字母 a–z、数字 0–9 和下划线 _，例如 yun_01。</small>'+
            name_input('')+new_password.replace('autocomplete=', 'required aria-describedby="pwd-help" autocomplete=')+
            '<small id="pwd-help">8–20 个字符，可使用中文、英文字母、数字、空格或符号，无需混合字符类型。</small>'+
            repeat.replace('autocomplete=', 'required autocomplete='),'提交申请')
    else:
        with db.connect() as c:
            user=db.session_user(c,token)
            if not user:
                raise AccessDenied('请先登录。')
            if path=='/contributions':
                title='用户贡献'
                content=contribution_table(c)
            elif path=='/profile':
                title='个人设置'
                content=f"<p>账户 ID · {esc(user['id'])}</p>"+form(name_input(user['name'])+
                    input_field('当前密码','current','type="password" required autocomplete="current-password"')+
                    '<p>仅修改用户名时，两项新密码留空。</p>'+new_password+repeat,'保存设置')
            else:
                admin(c,user['id'])
                title='用户管理'
                content=f'<p>待审批注册申请 · {pending_count(c)}</p>'
                rows=c.execute("SELECT u.id,u.name,u.active,COALESCE(a.level,'user') AS level FROM users u "
                               "LEFT JOIN account_access a ON a.user_id=u.id WHERE u.salt IS NOT NULL "
                               "ORDER BY CASE WHEN a.level='pending' THEN 0 ELSE 1 END,u.id")
                for r in rows:
                    role={'user':'普通用户','admin':'管理员','pending':'待审批'}[r['level']]
                    status=role if r['active'] or r['level']=='pending' else role+' · 已禁用'
                    content+=f"<section><h2>{esc(r['name'])} <small>{esc(r['id'])} · {status}</small></h2>"
                    if r['id']!=user['id']:
                        hidden=f"""<input type="hidden" name="id" value="{esc(r['id'])}"><input type="hidden" name="state" value="{state(r)}">"""
                        def action(key):
                            return hidden+f'<input type="hidden" name="action" value="{key}">'
                        selected=' selected' if r['level']=='admin' else ''
                        content+=form(action('authorize')+f'<label>账户权限<select name="level"><option value="user">普通用户</option><option value="admin"{selected}>管理员</option></select></label>','授权并启用')
                        if r['active'] or r['level']=='pending':
                            content+=f"<details><summary>禁用账户</summary>{form(action('disable'),'确认禁用')}</details>"
                        content+=f"<details><summary>重置密码</summary>{form(action('reset')+new_password+repeat,'确认重置密码')}</details>"
                    content+='</section>'
    return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · 原图校对台</title><script src="{prefix}/theme.js"></script>{extra_script}<link rel="stylesheet" href="{prefix}/theme.css"><link rel="stylesheet" href="{prefix}/login.css"></head><body><main class="member-panel login-content">
<label class="theme-picker">外观 <select id="theme-mode"><option value="auto">跟随系统</option><option value="light">浅色</option><option value="dark">深色</option></select></label><a href="{prefix}/">返回校对台</a><h1>{title}</h1><p role="status">{esc(message)}</p>{content}</main></body></html>"""
