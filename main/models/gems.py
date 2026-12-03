from django.db import models
from django.contrib import admin
from main.utils.mechanics import roll, random_word

from main.models.scales import ScaleType
from main.utils.mechanics import as_rid, asB2B, asShortB2B, roll, global_default
import json


# Gems
class GemPurity(models.IntegerChoices):
    UND = 0, "Undefined"
    GP1 = 1, "Purity 1"
    GP2 = 2, "Purity 2"
    GP3 = 3, "Purity 3"
    GP4 = 4, "Purity 4"
    GP5 = 5, "Purity 5"
    GP6 = 6, "Purity 6"
    GP7 = 7, "Purity 7"

class GemAlliance(models.IntegerChoices):
    UND = 0, "Non défini"
    SER = 1, "Sertie"
    ALL = 2, "Alliage"


class GemType(models.IntegerChoices):
    UND = 0, "Undefined"
    GT01 = 1, "AIG-OR"
    GT02 = 2, "ALM-BL"
    GT03 = 3, "AST-BL"
    GT04 = 4, "AST-BU"
    GT05 = 5, "AST-VI"
    GT06 = 6, "CYA-BU"
    GT07 = 7, "LDD-RI"
    GT08 = 8, "MUS-VP"
    GT09 = 9, "NEB-RO"
    GT10 = 10, "NEB-VE"
    GT11 = 11, "NEB-BP"
    GT12 = 12, "ODT-JA"
    GT13 = 13, "SCA-RC"
    GT14 = 14, "SCA-OR"
    GT15 = 15, "SEL-VL"
    GT16 = 16, "TOU-BU"
    GT17 = 17, "TOU-VI"
    GT18 = 18, "ZEB-BN"


class GemTypeDescription(models.IntegerChoices):
    UND = 0, "Undefined"
    GTD01 = 1, "Aigredon orange"
    GTD02 = 2, "Almaze blanche"
    GTD03 = 3, "Astérite blanche"
    GTD04 = 4, "Astérite bleue"
    GTD05 = 5, "Astérite violette"
    GTD06 = 6, "Cyanolithe bleue"
    GTD07 = 7, "Larme de Dragon Rouge Intense"
    GTD08 = 8, "Muska Violet Profond"
    GTD09 = 9, "Nébuleuse Rose"
    GTD10 = 10, "Nébuleuse Verte"
    GTD11 = 11, "Nébuleuse Bleue Pâle"
    GTD12 = 12, "Oeil de Tigre Jaune"
    GTD13 = 13, "Scarlatine Rouge Clair"
    GTD14 = 14, "Scarlatine Orangée"
    GTD15 = 15, "Sélifane Vert Lumineux"
    GTD16 = 16, "Tournelune Bleue"
    GTD17 = 17, "Tournelune Violette"
    GTD18 = 18, "Zébraïde Blanche Rayée de Noir"


class Gem(models.Model):
    name = models.CharField(default="", max_length=256, blank=True)
    rid = models.CharField(default="xxx", max_length=256, blank=True)
    code = models.CharField(default="", max_length=16)
    type_description = models.IntegerField(default=GemTypeDescription.UND, choices=GemTypeDescription.choices, blank=True)
    type = models.IntegerField(default=GemType.UND, choices=GemType.choices, blank=True)
    alliance = models.IntegerField(default=GemAlliance.UND, choices=GemAlliance.choices, blank=True)
    purity = models.IntegerField(default=GemPurity.UND, choices=GemPurity.choices, blank=True)
    size = models.IntegerField(default=0, blank=True)
    inertia = models.IntegerField(default=0, blank=True)
    enchantability = models.IntegerField(default=0, blank=True)
    artefatto = models.CharField(default="", max_length=128, blank=True)
    price = models.IntegerField(default=0, blank=True)
    scale_slots = models.IntegerField(default=0, blank=True)
    scale_type = models.IntegerField(default=ScaleType.UND, choices=ScaleType.choices, blank=True)

    @property
    def as_price(self):
        return f"{self.price} sol(s)"

    def fix(self):
        self.rid = as_rid(f"{self.name}")
        if self.type == GemType.UND:
            self.type = roll(explodes=False, faces=len(GemType.choices)-1)
            self.purity = roll(explodes=False, faces=len(GemPurity.choices)-1)
            self.size = roll(explodes=False, faces=30)
        self.scale_slots = self.purity
        for scale in self.scales:
            self.scale_slots -= scale.size
        self.price = self.purity * self.size
        self.inertia = 7 - self.purity
        self.enchantability = self.size + self.inertia
        self.type_description = self.type
        self.name = f"{self.get_type_description_display()} (Pureté {self.purity}, taille {self.size})"
        if self.alliance == GemAlliance.UND:
            x = roll(explodes=False,faces=12)
            if x >= 10:
                self.alliance = GemAlliance.ALL

            else:
                self.alliance = GemAlliance.SER

        if self.alliance == GemAlliance.ALL:
            self.name += f" (alliée)"
        else:
            self.name += f" (sertie)"
        # if len(self.artefatto):
        #     from main.models.artefatti import Artefatto
        #     artefatti = Artefatto.objects.filter(rid=self.artefatto)
        #     if len(artefatti):
        #         artefatto = artefatti.first()
        #         self.name += f" de {artefatto.name}"
        if len(self.code)==0:
            self.code = asShortB2B(random_word()).decode('utf-8').upper()

    @property
    def scales(self):
        from main.models.scales import Scale
        my_scales = Scale.objects.filter(gem=self.code)
        return my_scales

    @property
    def scales_str(self):
        l = []
        for scale in self.scales:
            l.append(f"{scale.name}")
        return "<br/>".join(l)

    def export_to_json(self):
        """
            :returns: JSON structure for the instance.
        """
        data = json.dumps(self, default=global_default, sort_keys=True, indent=4)
        st = json.loads(data)
        st["all_scales"] = []
        for scale in self.scales:
            _ = scale.export_to_json()
            st["all_scales"].append(_)
        return st

    @classmethod
    def take(cls, scale, artefatto):
        gems = cls.objects.filter(scale_type=scale.type, artefatto=artefatto.rid)
        print(f"Matching gems count: {len(gems)}")
        found = False
        gem = None
        if len(gems) > 0:
            for gem in gems:
                print(f"Scale size:{scale.size} Scale slots:{gem.scale_slots}")
                if gem.scale_slots >= scale.size:
                    print("Grabbing gem")
                    found = True
                    break
        if not found:
            print("New gem!")
            from main.models.gems import GemType
            gem = Gem()
            gem.artefatto = artefatto.rid
            gem.scale_type = scale.type
            gem.type = roll(explodes=False, faces=len(GemType.choices) - 1)
            gem.size = roll(explodes=False, faces=30)
            gem.purity = roll(explodes=False, faces=7 - scale.size) + scale.size
            gem.save()


        return gem

    @classmethod
    def match(cls, str):
        found_by_name = cls.objects.filter(name=str)
        found_by_rid = cls.objects.filter(rid=str)
        found_by_code = cls.objects.filter(code=str)
        if len(found_by_name) == 1:
            return found_by_name.first()
        if len(found_by_rid) == 1:
            return found_by_rid.first()
        if len(found_by_code) == 1:
            return found_by_code.first()
        return None


class GemAdmin(admin.ModelAdmin):
    from main.utils.mechanics import refix
    ordering = ['-price']
    list_display = ["code", "name", "alliance","scale_type", "scales_str", "type_description", "type", "artefatto", "purity", "size", "inertia", "enchantability",
                    "as_price"]
    list_filter = ["type", "size", "artefatto","purity"]
    search_fields = ['name']
    list_editable = ["size", "purity", "type","alliance"]
    actions = [refix]
