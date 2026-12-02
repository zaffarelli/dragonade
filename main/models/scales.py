from django.db import models
from django.contrib import admin
import json
from main.utils.mechanics import as_rid, asShortB2B, global_default, random_word


# Scales
class ScaleSize(models.IntegerChoices):
    UND = 0, "Undefined"
    SS1 = 1, "1 reflet"
    SS2 = 2, "2 reflets"
    SS3 = 3, "3 reflets"
    SS5 = 5, "5 reflets"
    SS7 = 7, "7 reflets"


class ScaleType(models.IntegerChoices):
    UND = 0, "Undefined"
    ST1 = 1, "Ecaille d'Activité"
    ST2 = 2, "Ecaille de Protection"
    ST3 = 3, "Ecaille d'Efficacité"
    ST4 = 4, "Griffe de Thanatos"
    ST5 = 5, "Grande Ecaille d'Activité"
    ST6 = 6, "Grande Ecaille de Protection"
    ST7 = 7, "Grande Ecaille d'Efficacité"
    ST8 = 8, "Grande Griffe de Thanatos"
    ST9 = 9, "Grande Ecaille de Narcos"
    ST10 = 10, "Grande Ecaille de Melidio"

class ScaleTypeCode(models.IntegerChoices):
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
    type_code = models.IntegerField(default=ScaleTypeCode.UND, choices=ScaleTypeCode.choices, blank=True)
    size = models.IntegerField(default=ScaleSize.UND, choices=ScaleSize.choices, blank=True)
    code = models.CharField(default="", max_length=16, blank=True)
    gem = models.CharField(default="", max_length=16, blank=True)
    effect = models.CharField(default="", max_length=128, blank=True)
    power = models.IntegerField(default=0, blank=True)

    def fix(self):
        self.name = self.effect + "_" + self.gem
        if len(self.code)==0:
            self.code = asShortB2B(random_word()).decode('utf-8').upper()
        print(f"Scale: {self.name} {self.code}")
        self.type_code = self.type
        if self.type in [1,2,3,4] :
            self.power = self.size
        elif self.type in [5,6,7,8,9]:
            self.power = self.size*2
        else:
            self.power = 20



    def export_to_json(self):
        """
            :returns: JSON structure for the instance.
        """
        data = json.dumps(self, default=global_default, sort_keys=True, indent=4)
        st = json.loads(data)
        st["type_str"] = ScaleType(self.type).label
        st["type_code"] = ScaleTypeCode(self.type).label
        st["size_str"] = ScaleSize(self.size).label
        return st

    @classmethod
    def take(cls, str):
        result = ScaleType.UND
        print(str)
        for s in ScaleTypeCode.choices:
            print(s)
            if s[1].lower() == str.strip().lower():
                result = s[0]
        return result


class ScaleAdmin(admin.ModelAdmin):
    from main.utils.mechanics import refix
    ordering = ['name']
    list_display = ["code", "name", "type", "effect", "size", "gem"]
    list_filter = []
    search_fields = ['name']
    list_editable = ["size","type"]
    actions = [refix]
