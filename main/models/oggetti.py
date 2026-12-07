import os

from django.db import models
from django.contrib import admin
from django.template.loader import get_template
import io
from xhtml2pdf import pisa
from django.conf import settings
from main.mixins.chiaroscuro_mixin import ChiaroscuroMixin
from main.utils.mechanics import as_rid, roll
import math
from colorfield.fields import ColorField


class OggettoCategory(models.IntegerChoices):
    NONE = 1, "n/a"
    BAG = 2, "Cuirs & Bagages"
    JUT = 3, "Jute, Fils & Cordes"
    LAI = 4, "Laine & lin"
    VEL = 5, "Velours & Soies"
    FEU = 6, "Feux"
    CUI = 7, "Poterie, Cuisine"
    OUT = 8, "Outillage"
    SOI = 9, "Soins"
    ECR = 10, "Ecriture"
    JOU = 11, "Jouer"
    LOC = 12, "Locomotion"
    SUS = 13, "Sustentation"
    HBS = 14, "Herbes de Soins"
    HBD = 15, "Herbes Diverses"
    REM = 16, "Remèdes & Antidotes"
    SEL = 17, "Sels Alchimiques"
    MEL = 18, "Armes de Mêlée"
    TIR = 19, "Armes de Tir"
    LAN = 20, "Armes de Lancer"
    AMU = 21, "Armures"
    ANA = 22, "Armes Naturelles"
    GEM = 23, "Gemmes & Joyaux"


class OggettoQuality(models.IntegerChoices):
    STD = 0, "Standard"
    QUA = 1, "de Qualité"
    EXC = 2, "d'Exception"
    MAI = 3, "de Maître"
    LEG = 4, "Légendaire"

class OggettoSubcategory(models.IntegerChoices):
    NONE = 0, ""
    LIGHT = 1, "Légère"
    MEDIUM = 2, "Médiane"
    HEAVY = 3, "Lourde"



class Oggetto(models.Model, ChiaroscuroMixin):
    class Meta:
        ordering = ['category']
        verbose_name = "Oggetto"
        verbose_name_plural = "Oggetti"

    name = models.CharField(default="", max_length=256)
    rid = models.CharField(default="xxx", max_length=256, blank=True)
    category = models.IntegerField(default=OggettoCategory.NONE, choices=OggettoCategory.choices)
    can_be_thrown = models.BooleanField(default=False, blank=True)
    plus_dom = models.IntegerField(default=0, null=True, blank=True)
    plus_dom_2m = models.IntegerField(default=0, null=True, blank=True)
    prot = models.IntegerField(default=0, null=True, blank=True)
    power = models.IntegerField(default=0, null=True, blank=True)

    quality = models.IntegerField(default=OggettoQuality.STD, choices=OggettoQuality.choices, null=True, blank=True)
    has_qualities = models.BooleanField(default=False, blank=True)

    engagement = models.IntegerField(default=0, null=True, blank=True)
    maneuver = models.IntegerField(default=0, null=True, blank=True)
    cover = models.CharField(default="", max_length=64, blank=True)
    color = ColorField(default="#808080", blank=True, null=True)
    gcode = models.CharField(default="xxx", max_length=3, blank=True)
    materiaux = models.CharField(default="", max_length=64, blank=True)
    related_skill = models.CharField(default="", max_length=32, blank=True)
    related_attribute = models.CharField(default="", max_length=8, blank=True)
    malus_AGI = models.IntegerField(default=0, null=True, blank=True)
    malus_DEX = models.IntegerField(default=0, null=True, blank=True)
    malus_VUE = models.IntegerField(default=0, null=True, blank=True)
    malus_OUI = models.IntegerField(default=0, null=True, blank=True)
    subcat = models.CharField(default="",max_length=64,blank=True)
    subcategory = models.IntegerField(default=OggettoSubcategory.NONE, choices=OggettoSubcategory.choices, blank=True)
    mod_adjust = models.IntegerField(default=0, null=True, blank=True)
    real_mod_adjust = models.IntegerField(default=0, null=True, blank=True)
    sogni = models.CharField(max_length=256, default="DEF", blank=True)

    range = models.IntegerField(default=0, null=True, blank=True)
    derived_from = models.CharField(default="", max_length=256, blank=True)

    force_min = models.IntegerField(default=0, null=True, blank=True)
    enc = models.FloatField(default=0, blank=True)
    enc_worn = models.FloatField(default=0, blank=True)
    resistance = models.IntegerField(default=0, blank=True)
    description = models.TextField(default="", max_length=1024, blank=True)
    price = models.FloatField(default=0, blank=True)
    real_price = models.FloatField(default=0, blank=True)
    quantity = models.FloatField(default=0.1, blank=True)
    mod_ini = models.IntegerField(default=0, blank=True)
    mod_dom = models.IntegerField(default=0, blank=True)
    mod_att = models.IntegerField(default=0, blank=True)
    special = models.BooleanField(default=False, blank=True)
    similitude = models.TextField(default="", max_length=1024, blank=True)

    skill_match = models.CharField(default="", max_length=32, blank=True)
    min_size = models.IntegerField(default=1, blank=True)
    max_size = models.IntegerField(default=20, blank=True)
    min_purity = models.IntegerField(default=1, blank=True)
    max_purity = models.IntegerField(default=7, blank=True)
    is_basic = models.BooleanField(default=False, blank=True)
    forcefix = models.BooleanField(default=False, blank=True)

    def fix(self):
        self.chiaroscuro()
        self.rid = as_rid(f"{self.name}")
        self.name = self.name.replace("  ", " ")
        self.name = self.name.strip()
        self.forcefix = False

        if self.category in [OggettoCategory.ANA]:  # Armes naturelles
            self.price = 0
            self.enc = 0
        if self.category in [OggettoCategory.MEL, OggettoCategory.TIR, OggettoCategory.LAN]:
            from main.utils.ref_dragonade import DRAGONADE_CHARACTER_STATISTICS
            self.skill_match = ""
            # print("SEARCH", self.name.upper())
            for skill in DRAGONADE_CHARACTER_STATISTICS['SKILLS']['WEAPONS']['LIST']:
                # print(f'  Test: [{skill["TEXT"].upper()}]')
                if skill["TEXT"].upper().strip() == self.name.upper().strip():
                    self.related_skill = skill["NAME"]
                    # print("     MATCH",skill["TEXT"].upper(), self.name.upper(), skill["NAME"])
                    break
                # else:
                #     print(f'     Not matching with [{self.name.upper()}]')
            if len(self.related_skill) > 0:
                skill_match = []
                related_skills = self.related_skill.upper().split(" ")
                for related_skill in related_skills:
                    for skill in DRAGONADE_CHARACTER_STATISTICS['SKILLS']['WEAPONS']['LIST']:
                        if skill["NAME"].upper() == related_skill:
                            skill_match.append(skill["TEXT"])
                            break
                self.skill_match = ", ".join(skill_match)
        if self.category == OggettoCategory.AMU:
            if self.malus_AGI > 0:
                self.malus_AGI = -self.malus_AGI
            if self.malus_DEX > 0:
                self.malus_DEX = -self.malus_DEX
            if self.malus_VUE > 0:
                self.malus_VUE = -self.malus_VUE
            if self.malus_OUI > 0:
                self.malus_OUI = -self.malus_OUI

            total = self.quality
            if total > 0:
                vals = [self.malus_AGI, self.malus_DEX, self.malus_VUE, self.malus_OUI]


            if len(self.cover) > 0:
                covs = self.cover.upper().split(" ")
                updated_cover = []
                for cov in covs:
                    if cov == "H":
                        updated_cover.append("H")
                    elif cov in ["A", "AS", "B1", "SA"]:
                        updated_cover.append("A")
                    elif cov in ["C"]:
                        updated_cover.append("C")
                    elif cov in ["B", "WA", "AW", "B2"]:
                        updated_cover.append("B")
                    elif cov in ["L", "SL", "LS"]:
                        updated_cover.append("L")
                    elif cov in ["M", "WL", "LW"]:
                        updated_cover.append("M")
                self.cover = " ".join(updated_cover)

            self.real_price = self.price * (self.quality + 1)**2

            self.real_mod_adjust = int(self.mod_adjust) + math.floor(int(self.quality) / 2)
            if len(self.materiaux) > 0:
                tr = 0
                cnt = 0
                materiaux = self.materiaux.split(", ")
                for materiau in materiaux:
                    if materiau == "Acier":
                        tr += 20
                        cnt += 1
                    elif materiau == "Tissu":
                        tr += 4
                        cnt += 1
                    elif materiau == "Caleb Raën Ron":
                        tr += 25
                        cnt += 1
                    elif materiau == "Cuir Souple":
                        tr += 8
                        cnt += 1
                    elif materiau == "Cuir Epais":
                        tr += 12
                        cnt += 1
                    elif materiau == "Bronze":
                        tr += 15
                        cnt += 1
                if cnt > 0:
                    self.resistance = math.ceil(tr / cnt) + self.quality

        if self.has_qualities:
            # Delete same objects with quality > 0
            for x in Oggetto.objects.filter(derived_from=self.rid):
                x.delete()
        # if len(self.derived_from) > 0:
        #     # If I'm a quality derivation, get data from parent
        #     parent = Oggetto.objects.filter(rid=self.derived_from).first()
        #     if parent:
        #         self.prot = parent.prot
        #         self.malus_AGI = parent.malus_AGI
        #         self.malus_DEX = parent.malus_DEX
        #         self.malus_VUE = parent.malus_VUE
        #         self.malus_OUI = parent.malus_OUI
        #         self.price = parent.price
        #         self.enc = parent.enc
        #         self.cover = parent.cover
        #         self.is_basic = False
        #         self.materiaux = parent.materiaux

    def propagate(self):
        if self.has_qualities:
            print(f"After save for {self.rid}")
            # Create objects with quality > 0
            for q in OggettoQuality.values:
                if q not in [0]:
                    o = Oggetto()
                    o.name = f"{self.name} {OggettoQuality.labels[q]}"
                    o.derived_from = self.rid
                    o.quality = q
                    o.category = self.category
                    o.has_qualities = False
                    o.prot = self.prot
                    o.subcategory = self.subcategory
                    o.malus_AGI = self.malus_AGI
                    o.malus_DEX = self.malus_DEX
                    o.malus_VUE = self.malus_VUE
                    o.malus_OUI = self.malus_OUI
                    o.force_min = self.force_min
                    o.description = f'Identique à <i>{self.name}</i> en qualité <i>{OggettoQuality.labels[q]}</i>'
                    o.price = self.price
                    o.enc = self.enc
                    o.cover = self.cover
                    o.is_basic = False
                    o.subcat = self.subcat
                    o.materiaux = self.materiaux
                    o.save()

    def __str__(self):
        return f"{self.name} [{self.get_category_display()}]"

    def applyValuePush(self, att, val):
        setattr(self, att, val)
        self.save()
        return True

    def covers(self, str=""):
        res = False
        if self.category == OggettoCategory.AMU:
            if self.cover != "":
                keys = self.cover.split(" ")
                for key in keys:
                    if str == key:
                        return True
        return res

    def export_to_json(self):
        self.model_to_data()
        return self._data

    def co_push(self):
        self._data["category_text"] = self.get_category_display()
        self._data["subcategory_text"] = self.get_subcategory_display()

    @property
    def related_skill_name(self):
        names = []
        if self.category in [OggettoCategory.MEL, OggettoCategory.TIR, OggettoCategory.LAN]:
            if self.related_skill != "":
                from main.utils.ref_dragonade import CHARACTER_STATISTICS
                skills = self.related_skill.upper().strip().split(" ")
                for s in skills:
                    s
                    for skill in CHARACTER_STATISTICS['SKILLS']['WEAPONS']['LIST']:
                        if skill["NAME"].upper().strip() == s:
                            names.append(skill["TEXT"])
        return ", ".join(names)

    # @classmethod
    # def export_to_pdf(cls):
    #     context = {"categories": [], "full_name": "Equipement"}
    #     context["spells"] = [i.export_to_json() for i in cls.objects.all().order_by("category","name")]
    #     template = get_template('main/PDF/extract.html')
    #     html = template.render(context)
    #     filename = os.path.join(settings.MEDIA_ROOT, 'pdf/extracts/incantessimi.pdf')
    #     es_pdf = open(filename, 'wb')
    #     pdf = pisa.pisaDocument(io.BytesIO(html.encode('utf-8')), es_pdf)
    #     if not pdf.err:
    #         es_pdf.close()
    #     else:
    #         print(pdf.err)

    @classmethod
    def references(klass):
        list = []
        for item in klass.objects.order_by("-category", "name"):
            list.append({"name": '[' + item.get_category_display()[:4] + '] ' + item.name, "rid": item.rid})
        return list

    @classmethod
    def extract_all(cls):
        list = []
        for item in cls.objects.order_by("name").exclude(special=True).order_by("category"):
            list.append({"name": item.name, "rid": item.rid, "price": item.price, "enc": item.enc})
            price = f"{int(item.price):2}s {int(item.price * 100) % 100:2}d"
            print(f"{item.name.strip():30}µ{item.rid:30}µ{item.get_category_display():50}µ{price:20} µ{item.enc:5}§")
        return list

    @classmethod
    def spawn(cls):
        item = cls()
        item.name = f"Nouveau ({roll(faces=12)}-{roll(faces=12)}-{roll(faces=12)})"
        item.save()
        return item.id

    @classmethod
    def export_to_pdf(cls):
        import datetime
        context = {"full_name": "Equipment", "release_date": datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        context["type"] = "oggetto"
        context["categories"] = {}

        for k, v in OggettoCategory.choices:
            if k > 1:
                context["categories"][v] = [i.export_to_json() for i in cls.objects.filter(category=k).exclude(special=True).order_by("subcat","quality","name")]

        template = get_template('main/PDF/extract.html')
        html = template.render(context)
        filename = os.path.join(settings.MEDIA_ROOT, 'pdf/extracts/oggetti.pdf')
        es_pdf = open(filename, 'wb')
        pdf = pisa.pisaDocument(io.BytesIO(html.encode('utf-8')), es_pdf)
        if not pdf.err:
            es_pdf.close()
        else:
            print(pdf.err)


def cat_from_first(modeladmin, request, queryset):
    if len(queryset) > 2:
        cat = ""
        for item in queryset:
            if cat == "":
                cat = item.category
            else:
                item.category = cat
                item.save()
    short_description = "Category from the first item"

def forcefix_all(modeladmin, request, queryset):
    for item in queryset:
        item.forcefix = True
        item.save()
    short_description = "Forcefix all"



class OggettoAdmin(admin.ModelAdmin):
    from main.utils.mechanics import refix
    ordering = ['cover', "quality", 'name']
    # Armors
    # list_display = ["name", "category", "cover", "enc", "price", "materiaux",'mod_adjust', "prot", "quality",
    #                 "malus_AGI", "malus_DEX",
    #                 "malus_VUE", "malus_OUI", "force_min"
    #                 ]
    # list_editable = ["category", "cover", "materiaux", "prot", "quality", "force_min", "malus_AGI", "malus_DEX",
    #                  "malus_VUE", "malus_OUI",'mod_adjust',"enc", "price"]
    # Weapons
    list_display = ["rid", "name","forcefix","subcat","subcategory", "has_qualities", "prot", "malus_AGI", "malus_DEX", "malus_VUE", "malus_OUI", "real_price",
                    "category", "is_basic", "cover",
                    "materiaux", "enc","enc_worn", "price", "resistance", "force_min"]
    list_editable = ["name","forcefix", "has_qualities","subcat","subcategory", "prot", "enc", "price",
                     "is_basic"]
    # Gems
    # list_display = ["name", "category", "rid","gcode","color","min_size","max_size","min_purity","max_purity"]
    # list_editable = ["gcode","min_size","max_size","min_purity","max_purity","color"]
    list_filter = ["category","subcat", "subcategory","quality", "has_qualities", "is_basic", "can_be_thrown", "special", "materiaux", "cover"]
    search_fields = ['name']
    actions = [refix, cat_from_first,forcefix_all]
