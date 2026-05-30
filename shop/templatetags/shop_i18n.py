from django import template

from shop.site_i18n import translate_catalog_name


register = template.Library()


@register.filter
def catalog_name(value, language_code):
    return translate_catalog_name(value, language_code)
