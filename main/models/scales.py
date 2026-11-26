from django.db import models
from django.contrib import admin

from main.utils.mechanics import as_rid, asShortB2B


# Scales
class ScaleSize(models.IntegerChoices):
    UND = 0, "Undefined"
    SS1 = 1, "1 slot"
    SS2 = 2, "3 slots"
    SS3 = 3, "5 slots"
    SS4 = 4, "7 slots"


class ScaleType(models.IntegerChoices):
    UND = 0, "Undefined"
    ST1 = 1, "A"
    ST2 = 2, "P"
    ST3 = 3, "E"
    ST4 = 4, "T"
    ST5 = 5, "GA"
    ST6 = 6, "GP"
    ST7 = 7, "GE"
    ST8 = 8, "GT"
    ST9 = 9, "GN"
    ST10 = 10, "GM"


class Scale(models.Model):
    name = models.CharField(default="", max_length=256)
    type = models.IntegerField(default=ScaleType.UND, choices=ScaleType.choices, blank=True)
    size = models.IntegerField(default=ScaleSize.UND, choices=ScaleSize.choices, blank=True)
    rid = models.CharField(default="xxx", max_length=256, blank=True)
    code = models.CharField(default="", max_length=16)
    gem = models.CharField(default="", max_length=16)
    power = models.CharField(default="", max_length=128)

    def fix(self):
        self.name = self.power
        self.rid = as_rid(f"{self.name}")
        self.code = asShortB2B(self.rid).decode('utf-8').upper()
        self.price = self.purity * self.size
        self.inertia = 7 - self.purity
        self.enchantability = self.size + self.inertia

    @classmethod
    def take(cls, str):
        result = ScaleType.UND
        for s in ScaleType.choices:
            if s[1].lower() == str.lower():
                result = s[0]
        return result


class ScaleAdmin(admin.ModelAdmin):
    from main.utils.mechanics import refix
    ordering = ['name']
    list_display = ["code", "rid", "name", "power", "size", "gem"]
    list_filter = []
    search_fields = ['name']
    list_editable = ["size"]
    actions = [refix]
