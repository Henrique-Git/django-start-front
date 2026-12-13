from django import template
from django.utils.translation import to_locale

register = template.Library()


@register.filter
def to_locale_filter(language_code):
    return to_locale(language_code)
