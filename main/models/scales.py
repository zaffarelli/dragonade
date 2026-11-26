from django.db import models
from django.contrib import admin

from main.utils.mechanics import as_rid, asB2B, asShortB2B
from main.views.chiaroscuro import artefatti_filters


# Scales

class ScaleSize(models.IntegerChoices):
    UND = 0, "Undefined"
    SS1 = 1, "1 slot"
    SS2 = 2, "3 slots"
    SS3 = 3, "5 slots"
    SS4 = 4, "7 slots"


class Scale(models.Model):
    name = models.CharField(default="", max_length=256)
    size = models.IntegerField(default=ScaleSize.UND, choices=ScaleSize.choices, blank=True)
    rid = models.CharField(default="xxx", max_length=256, blank=True)
    code = models.CharField(default="", max_length=16)

    def fix(self):
        self.rid = as_rid(f"{self.name}")
        self.code = asShortB2B(self.rid).decode('utf-8').upper()
        self.price = self.purity * self.size
        self.inertia = 7 - self.purity
        self.enchantability = self.size + self.inertia


class ScaleAdmin(admin.ModelAdmin):
    from main.utils.mechanics import refix
    ordering = ['name']
    list_display = ["name", "size"]
    list_filter = []
    search_fields = ['name']
    list_editable = ["size"]
    actions = [refix]
