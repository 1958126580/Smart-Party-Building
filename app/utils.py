# -*- coding: utf-8 -*-
"""
Utility functions for Smart Party Building System.
Provides helper functions for validation, formatting, and common operations.
"""

import re
from datetime import datetime, date
from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user


def admin_required(f):
    """Decorator to require admin role for access."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('请先登录', 'error')
            return redirect(url_for('main.login'))
        if current_user.role != 'admin':
            flash('您没有权限执行此操作', 'error')
            return redirect(url_for('main.dashboard'))
        return f(*args, **kwargs)
    return decorated_function


def validate_phone(phone):
    """
    Validate Chinese mobile phone number.

    Args:
        phone: Phone number string

    Returns:
        bool: True if valid, False otherwise
    """
    if not phone:
        return True  # Optional field
    pattern = r'^1[3-9]\d{9}$'
    return bool(re.match(pattern, phone))


def validate_email(email):
    """
    Validate email address format.

    Args:
        email: Email address string

    Returns:
        bool: True if valid, False otherwise
    """
    if not email:
        return True  # Optional field
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_id_card(id_card):
    """
    Validate Chinese ID card number (18 digits).

    Args:
        id_card: ID card number string

    Returns:
        bool: True if valid, False otherwise
    """
    if not id_card:
        return True  # Optional field
    pattern = r'^\d{17}[\dXx]$'
    return bool(re.match(pattern, id_card))


def format_date(date_obj, format_str='%Y年%m月%d日'):
    """
    Format date object to Chinese date string.

    Args:
        date_obj: Date or datetime object
        format_str: Format string

    Returns:
        str: Formatted date string or '-' if None
    """
    if date_obj is None:
        return '-'
    if isinstance(date_obj, datetime):
        date_obj = date_obj.date()
    return date_obj.strftime(format_str)


def format_datetime(datetime_obj, format_str='%Y年%m月%d日 %H:%M'):
    """
    Format datetime object to Chinese datetime string.

    Args:
        datetime_obj: Datetime object
        format_str: Format string

    Returns:
        str: Formatted datetime string or '-' if None
    """
    if datetime_obj is None:
        return '-'
    return datetime_obj.strftime(format_str)


def parse_date(date_str, format_str='%Y-%m-%d'):
    """
    Parse date string to date object.

    Args:
        date_str: Date string
        format_str: Format string

    Returns:
        date: Date object or None if parsing fails
    """
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, format_str).date()
    except ValueError:
        return None


def parse_datetime(datetime_str, format_str='%Y-%m-%dT%H:%M'):
    """
    Parse datetime string to datetime object.

    Args:
        datetime_str: Datetime string
        format_str: Format string

    Returns:
        datetime: Datetime object or None if parsing fails
    """
    if not datetime_str:
        return None
    try:
        return datetime.strptime(datetime_str, format_str)
    except ValueError:
        return None


def calculate_party_age(join_date):
    """
    Calculate party membership age in years.

    Args:
        join_date: Date of joining the party

    Returns:
        int: Years of party membership
    """
    if not join_date:
        return 0
    today = date.today()
    years = today.year - join_date.year
    if (today.month, today.day) < (join_date.month, join_date.day):
        years -= 1
    return max(0, years)


def calculate_age(birth_date):
    """
    Calculate age in years from birth date.

    Args:
        birth_date: Date of birth

    Returns:
        int: Age in years
    """
    if not birth_date:
        return 0
    today = date.today()
    years = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        years -= 1
    return max(0, years)


def get_member_type_color(member_type):
    """
    Get CSS color class for member type.

    Args:
        member_type: Party member type string

    Returns:
        str: CSS class name
    """
    colors = {
        '正式党员': 'tag-red',
        '预备党员': 'tag-orange',
        '入党积极分子': 'tag-blue',
        '入党申请人': 'tag-gray'
    }
    return colors.get(member_type, 'tag-gray')


def get_status_color(status):
    """
    Get CSS color class for status.

    Args:
        status: Status string

    Returns:
        str: CSS class name
    """
    colors = {
        'completed': 'tag-green',
        'scheduled': 'tag-orange',
        'upcoming': 'tag-purple',
        'ongoing': 'tag-blue',
        'cancelled': 'tag-gray',
        'paid': 'tag-green',
        'unpaid': 'tag-orange',
        'published': 'tag-green',
        'draft': 'tag-gray'
    }
    return colors.get(status, 'tag-gray')


def truncate_text(text, length=100, suffix='...'):
    """
    Truncate text to specified length.

    Args:
        text: Text to truncate
        length: Maximum length
        suffix: Suffix to add if truncated

    Returns:
        str: Truncated text
    """
    if not text:
        return ''
    if len(text) <= length:
        return text
    return text[:length].rsplit(' ', 1)[0] + suffix


def safe_int(value, default=None):
    """
    Safely convert value to integer.

    Args:
        value: Value to convert
        default: Default value if conversion fails

    Returns:
        int or default: Converted integer or default
    """
    if value is None or value == '':
        return default
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


def safe_float(value, default=None):
    """
    Safely convert value to float.

    Args:
        value: Value to convert
        default: Default value if conversion fails

    Returns:
        float or default: Converted float or default
    """
    if value is None or value == '':
        return default
    try:
        return float(value)
    except (ValueError, TypeError):
        return default


def get_current_month():
    """
    Get current month in YYYY-MM format.

    Returns:
        str: Current month string
    """
    return datetime.now().strftime('%Y-%m')


def get_month_range(month_str):
    """
    Get start and end dates for a month.

    Args:
        month_str: Month string in YYYY-MM format

    Returns:
        tuple: (start_date, end_date)
    """
    try:
        year, month = map(int, month_str.split('-'))
        start_date = date(year, month, 1)
        if month == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month + 1, 1)
        return start_date, end_date
    except (ValueError, AttributeError):
        return None, None
