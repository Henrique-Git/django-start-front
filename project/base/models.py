from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.models import Page
from wagtail.search import index


class StandardPage(Page):
    content = RichTextField(blank=True, verbose_name=_("content"))
    keywords = models.TextField(
        max_length=256,
        blank=True,
        verbose_name=_("keywords"),
    )

    class Meta:
        verbose_name = _("standard page")
        verbose_name_plural = _("standard pages")

    content_panels = Page.content_panels + [
        FieldPanel("content"),
    ]

    promote_panels = Page.promote_panels + [
        FieldPanel("keywords"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField("content"),
        index.SearchField("keywords"),
    ]
