from django import template
from django.utils import timezone
from datetime import timedelta

register = template.Library()

@register.filter
def add_minutes(start_time, minutes):
    if start_time:
        now = timezone.localtime()
        today = now.date()
        full_datetime = timezone.make_aware(timezone.datetime.combine(today, start_time))
        return full_datetime + timedelta(minutes=int(minutes))
    return start_time

@register.filter
def is_past_time(date, time_to_check):
    now = timezone.localtime()
    if hasattr(time_to_check, 'hour'):
        combined = timezone.make_aware(timezone.datetime.combine(date, time_to_check.time()))
        return now > combined
    return False

@register.filter
def is_future_time(date, time_to_check):
    now = timezone.localtime()
    if hasattr(time_to_check, 'hour'):
        combined = timezone.make_aware(timezone.datetime.combine(date, time_to_check.time()))
        return now < combined
    return False

@register.filter
def is_today(value):
    now = timezone.localtime()
    return value == now.date()
