from django.db import models
from django.contrib import admin
from django.template.loader import get_template

from main.mixins.chiaroscuro_mixin import ChiaroscuroMixin
from main.utils.mechanics import as_rid, roll
import math
import io
import os
from django.conf import settings
from xhtml2pdf import pisa


# class IncantessimoDifficulty(models.IntegerChoices):
#     VERY_EASY = 5, "Très Facile"
#     EASY = 10, "Facile"
#     AVERAGE = 15, "Moyenne"
#     HARD = 20, "Difficile"
#     VERY_HARD = 25, "Très Difficile"
#     MYTHIC = 30, "Mythique"
#     LEGENDARY = 35, "Légendaire"

class IncantessimoDiff(models.IntegerChoices):
    NONE = 0, "Indéterminé"
    VERY_EASY = 1, "Très Facile"
    EASY = 2, "Facile"
    AVERAGE = 3, "Moyenne"
    HARD = 4, "Difficile"
    VERY_HARD = 5, "Très Difficile"
    MYTHIC = 6, "Mythique"
    LEGENDARY = 7, "Légendaire"


class IncantessimoGround(models.IntegerChoices):
    NONE = 0, "-"
    SANCTUARY = 1, "Sanctuaire"
    DESERT = 2, "Désert"
    MOUNTS = 3, "Monts"
    CITY = 4, "Cité"
    FOREST = 5, "Forêt"
    PLAIN = 6, "Plaine"
    HILLS = 7, "Collines"
    BRIDGE = 8, "Pont"
    RIVER = 9, "Fleuve"
    LAKE = 10, "Lac"
    SWAMP = 11, "Marais"
    DESOLATION = 12, "Désolation"
    CHASM = 13, "Gouffre"
    NECROPOLIS = 14, "Nécropole"
    SPECIAL = 666, "Voir Texte"


class IncantessimoHour(models.IntegerChoices):
    NONE = 0, "-"
    SHIP = 1, "Vaisseau"
    SIREN = 2, "Sirène"
    FALCON = 3, "Faucon"
    CROWN = 4, "Couronne"
    DRAGON = 5, "Dragon"
    SWORDS = 6, "Epées"
    HARP = 7, "Lyre"
    SNAKE = 8, "Serpent"
    FLYING_FISH = 9, "Poisson-Acrobate"
    SPIDER = 10, "Araignée"
    REED = 11, "Roseau"
    SLEEPY_CASTLE = 12, "Château-Dormant"
    SPECIAL = 666, "Voir Texte"


class IncantessimoEmanation(models.IntegerChoices):
    NONE = 0, "-"
    WAVY = 1, "Ondée"
    FLOW = 2, "Flux"
    FLUENT = 3, "Courant"
    WAVE = 4, "Vague"
    TIDE = 5, "Marée"
    FLUSH = 6, "Ras"
    SURGING = 7, "Déferlante"
    SPECIAL = 666, "Voir Texte"


class IncantessimoConsistency(models.IntegerChoices):
    NONE = 0, "-"
    SPIRIT = 1, "Humeur"
    STEAM = 2, "Vapeur"
    FLUID = 3, "Fluide"
    CITY = 4, "Précipité"
    CONGESTION = 5, "Congestion"
    CLUSTER = 6, "Amas"
    CRYSTAL = 7, "Cristal"
    SPECIAL = 666, "Voir Texte"


class IncantessimoElement(models.IntegerChoices):
    NONE = 0, "-"
    WATER = 1, "Eau"
    FIRE = 2, "Feu"
    EARTH = 3, "Terre"
    AIR = 4, "Air"
    WOOD = 5, "Bois"
    METAL = 6, "Métal"
    HEPTA = 7, "Septième"
    SPECIAL = 666, "Voir Texte"


class IncantessimoCategory(models.IntegerChoices):
    NONE = 0, "-"
    INCANTATION = 1, "Incantation"
    RITUAL = 2, "Rituel"
    PENTACLE = 3, "Pentacle"


class IncantessimoPath(models.IntegerChoices):
    NONE = 0, "-"
    GENERIC = 1, "Générique"
    HYPNOS = 2, "Hypnos"
    ONIROS = 3, "Oniros"
    NARCOS = 4, "Narcos"
    THANATOS = 5, "Thanatos"
    MORPHEOS = 6, "Morphos"


class IncantessimoRoll(models.IntegerChoices):
    NONE = 0, "-"
    CONTEMPLATIVE = 1, "Contemplatif"
    DESTRUCTIVE = 2, "Destructif"
    DYNAMIC = 3, "Dynamique"
    GENERATIVE = 4, "Génératif"
    MNEMONIC = 5, "Mnémonique"
    STATIC = 6, "Statique"


class IncantessimoResistance(models.IntegerChoices):
    NONE = 0, "-"
    CONTEMPLATIVE = 1, "Contemplatif"
    DESTRUCTIVE = 2, "Destructif"
    DYNAMIC = 3, "Dynamique"
    GENERATIVE = 4, "Génératif"
    MNEMONIC = 5, "Mnémonique"
    STATIC = 6, "Statique"
    SPECIAL = 7, "Spécial"


class IncantessimoCastingTime(models.IntegerChoices):
    INSTANT = 0, "Instantané"
    TURN = 1, "Tour"
    MINUTE = 2, "Minute"
    HOUR = 3, "Demi HD"
    DRACONIC_HOUR = 4, "HD"
    DAY = 5, "Jour"
    WEEK = 6, "Semaine"


class IncantessimoFallback(models.IntegerChoices):
    NONE = 0, "n/a"
    CHARGE_1 = 1, "1C/E"
    CHARGE_3 = 2, "*C/N"


class IncantessimoDuration(models.IntegerChoices):
    INSTANT = 0, "Immédiat"
    TURN = 1, "Tour"
    TURNS = 2, "Tours"
    MINUTE = 3, "Minute"
    MINUTES = 4, "Minutes"
    DRACONIC_HOUR = 5, "HD"
    NEXT_BIRTH_HOUR = 6, "PHN"
    ONE_WEEK = 7, "Semaine"
    ONE_MONTH = 8, "Mois"
    ONE_YEAR = 9, "Année"
    ONE_DECADE = 10, "Décade"
    PERMANENT = 11, "Permanent"
    SPECIAL = 12, "Spécial"


class IncantessimoArea(models.IntegerChoices):
    NONE = 0, "N/A"
    PERSONAL = 1, "HR"
    WILLPOWER = 2, "VOL m"
    CREATURE = 3, "Créature"
    CREATURES = 4, "VOL Créatures"
    SPECIAL = 5, "Spécial"


class IncantessimoRange(models.IntegerChoices):
    NONE = 0, "N/A"
    PERSONAL = 1, "HR"
    TOUCH = 2, "Toucher"
    EMPATHY1 = 3, "EMP m"
    EMPATHY2 = 4, "EMPx2 m"
    EMPATHY3 = 5, "EMPx4 m"
    EMPATHY4 = 6, "EMPx6 m"
    EMPATHY5 = 7, "EMPx10 m"
    SPECIAL = 8, "Spécial"


class Incantessimo(models.Model, ChiaroscuroMixin):
    class Meta:
        ordering = ["-spell_ready", 'name']
        verbose_name = "Incantessimo"
        verbose_name_plural = "Incantessimi"

    name = models.CharField(default="", max_length=256)
    rid = models.CharField(default="xxx", max_length=256, blank=True)
    pentacle_code = models.CharField(default="", max_length=16, blank=True)
    code = models.CharField(default="", max_length=16, blank=True)
    alternative_names = models.CharField(default="", max_length=512, blank=True)
    casting_time = models.PositiveIntegerField(default=1, blank=True)
    ground_charge = models.PositiveIntegerField(default=IncantessimoGround.NONE, choices=IncantessimoGround.choices, blank=True)
    hour_charge = models.PositiveIntegerField(default=IncantessimoHour.NONE, choices=IncantessimoHour.choices, blank=True)
    emanation_charge = models.PositiveIntegerField(default=IncantessimoEmanation.NONE, choices=IncantessimoEmanation.choices, blank=True)
    consistency_charge = models.PositiveIntegerField(default=IncantessimoConsistency.NONE, choices=IncantessimoConsistency.choices, blank=True)
    elemental_charge = models.PositiveIntegerField(default=IncantessimoElement.NONE, choices=IncantessimoElement.choices, blank=True)
    dps = models.PositiveIntegerField(default=3, blank=True)
    charge = models.PositiveIntegerField(default=0, blank=True)
    songe = models.PositiveIntegerField(default=0, blank=True)
    resistance = models.PositiveIntegerField(default=IncantessimoResistance.NONE, choices=IncantessimoResistance.choices, blank=True)

    difficulty = models.PositiveIntegerField(default=IncantessimoDiff.NONE, choices=IncantessimoDiff.choices, blank=True)
    original_casting_cost = models.CharField(default="-", max_length=1024, blank=True)
    description = models.TextField(default="", max_length=2048, blank=True)
    composantes = models.TextField(default="-", max_length=1024, blank=True)
    path = models.PositiveIntegerField(default=IncantessimoPath.NONE, choices=IncantessimoPath.choices, blank=True)
    category = models.PositiveIntegerField(default=IncantessimoCategory.NONE, choices=IncantessimoCategory.choices, blank=True)
    ref = models.CharField(default="RDD 2nd p.", max_length=32, blank=True)
    source = models.CharField(default="-", max_length=64, blank=True)
    ti = models.PositiveIntegerField(default=IncantessimoCastingTime.INSTANT, choices=IncantessimoCastingTime.choices, blank=True)
    area = models.PositiveIntegerField(default=IncantessimoArea.NONE, choices=IncantessimoArea.choices, blank=True)
    range = models.PositiveIntegerField(default=IncantessimoRange.NONE, choices=IncantessimoRange.choices, blank=True)
    duration = models.PositiveIntegerField(default=IncantessimoDuration.INSTANT, choices=IncantessimoDuration.choices, blank=True)
    roll = models.PositiveIntegerField(default=IncantessimoRoll.NONE, choices=IncantessimoRoll.choices, blank=True)
    fallback = models.PositiveIntegerField(default=IncantessimoFallback.NONE, choices=IncantessimoFallback.choices, blank=True)
    spell_ready = models.BooleanField(default=False, blank=True)
    power = models.IntegerField(default=0, blank=True)
    power_boost = models.IntegerField(default=0, blank=True)
    avoid_original_cost = models.BooleanField(default=False, blank=True)
    famous_high_dreamers = models.TextField(default="", max_length=512, blank=True)
    sogni = models.CharField(max_length=256, default="DEF", blank=True)

    def value_shift(self, param, back):
        current_value = getattr(self, param)
        if param == "ground_charge":
            dataset = IncantessimoGround.values
        elif param == "hour_charge":
            dataset = IncantessimoHour.values
        elif param == "elemental_charge":
            dataset = IncantessimoElement.values
        elif param == "emanation_charge":
            dataset = IncantessimoEmanation.values
        elif param == "consistency_charge":
            dataset = IncantessimoConsistency.values
        elif param == "category":
            dataset = IncantessimoCategory.values
        elif param == "ti":
            dataset = IncantessimoCastingTime.values
        elif param == "fallback":
            dataset = IncantessimoFallback.values
        elif param == "duration":
            dataset = IncantessimoDuration.values
        elif param == "roll":
            dataset = IncantessimoRoll.values
        elif param == "resistance":
            dataset = IncantessimoResistance.values
        # elif param == "diff":
        #     dataset = IncantessimoDifficulty.values
        #     mod = 5
        elif param == "difficulty":
            dataset = IncantessimoDiff.values
        elif param == "range":
            dataset = IncantessimoRange.values
        elif param == "area":
            dataset = IncantessimoArea.values
        elif param == "path":
            dataset = IncantessimoPath.values
        else:
            print(f"Unknown param {param} for {self.type}")
        next_value_index = 0
        for k, v in enumerate(dataset):
            if v == current_value:
                next_value_index = (k + back) % len(dataset)
        setattr(self, param, dataset[next_value_index])
        self.save()

    def fix(self):
        self.chiaroscuro()
        from main.utils.mechanics import asB2B
        while self.name.find('  ') != -1:
            self.name.replace("  ", " ")
        self.name.strip()
        self.rid = as_rid(f"{self.name}")
        self.code = asB2B(self.name).decode('utf-8').upper()
        if self.source == "Dragonade":
            self.ref = "Zaffarelli"
        if not self.avoid_original_cost:
            _ = self.conversion
        self.charge = 0
        self.charge += 1 if self.ground_charge != IncantessimoGround.NONE else 0
        self.charge += 1 if self.hour_charge != IncantessimoHour.NONE else 0
        self.charge += 1 if self.emanation_charge != IncantessimoEmanation.NONE else 0
        self.charge += 1 if self.consistency_charge != IncantessimoConsistency.NONE else 0
        self.charge += 1 if self.elemental_charge != IncantessimoElement.NONE else 0

        x = self.roll
        if not type(x) == int:
            self.roll = IncantessimoRoll.NONE
        x = self.resistance
        if not type(x) == int:
            self.resistance = IncantessimoResistance.NONE

        charges_ok = True
        if self.category == IncantessimoCategory.INCANTATION:
            if self.charge != 3:
                charges_ok = False
            if self.ti > IncantessimoCastingTime.TURN:
                self.duration = IncantessimoCastingTime.TURN
        elif self.category == IncantessimoCategory.RITUAL:
            if self.charge != 4:
                charges_ok = False
            if self.ti < IncantessimoCastingTime.MINUTE:
                self.ti = IncantessimoCastingTime.MINUTE
        elif self.category == IncantessimoCategory.PENTACLE:
            if self.charge != 5:
                charges_ok = False
            self.ti = IncantessimoCastingTime.INSTANT
            self.duration = IncantessimoDuration.NEXT_BIRTH_HOUR
        self.update_power()
        self.spell_ready = len(self.description) > 0

    def update_power(self):
        self.power = int(self.difficulty) + int(self.dps) + self.songe * 7 + self.category*2 + self.ti*2 + (self.fallback*3) + self.area+self.duration + int(self.range) + int(self.dps)*2
        self.power += int(self.power_boost)
        self.power = round(self.power/5)

    @classmethod
    def all_dreams(cls):
        items = cls.objects.all()
        for item in items:
            item.sogni = "DEF SRP JDF EFDM"
            item.save()

    def __str__(self):
        return f"{self.name} ({self.get_path_display()} {self.get_category_display()}) "

    @property
    def str_charges(self):
        str = f"{self.get_ground_charge_display()} {self.get_hour_charge_display()} {self.get_emanation_charge_display()} {self.get_consistency_charge_display()} {self.get_elemental_charge_display()}"
        return str

    def export_to_json(self):
        self.model_to_data()
        return self._data

    def co_push(self):
        """
            The Chiaroscuro push function add more fields to the data structure prepared, like addition interpretation of values or alternative names.
        """
        self._data['duration_str'] = self.get_duration_display()
        self._data['range_str'] = self.get_range_display()
        self._data['area_str'] = self.get_area_display()
        self._data['ti_str'] = self.get_ti_display()
        self._data['roll'] = self.get_roll_display()
        self._data['resistance'] = self.get_resistance_display()
        self._data['difficulty_str'] = self.get_difficulty_display()
        self._data['difficulty_val'] = self.difficulty * 5
        self._data['path'] = self.get_path_display()
        self._data['category'] = self.get_category_display()
        self._data['ground_charge_str'] = self.get_ground_charge_display()
        self._data['hour_charge_str'] = self.get_hour_charge_display()
        self._data['emanation_charge_str'] = self.get_emanation_charge_display()
        self._data['consistency_charge_str'] = self.get_consistency_charge_display()
        self._data['elemental_charge_str'] = self.get_elemental_charge_display()
        self._data['fallback_str'] = self.get_fallback_display()

    def toJson(self):
        import json
        self.export_to_json()
        struct = json.loads(json.dumps(self.data))
        return struct

    def applyValuePush(self, att, val):
        if type(getattr(self, att)) == int:
            setattr(self, att, int(val))
        else:
            setattr(self, att, val)
        self.save()
        return True

    @property
    def conversion(self):
        str = ""
        if len(self.original_casting_cost) > 1:
            chunks = self.original_casting_cost.split(' ')
            old_diff = int(chunks[0][1:])
            old_dps = chunks[1][1:]
            if '+' in old_dps:
                old_dps = old_dps[:1]
            diff = int((-1 * math.ceil(old_diff / 2)) * 5)
            diff_pen = old_diff % 2
            dps = int(old_dps) + diff_pen
            self.difficulty = int(diff / 5)
            self.dps = dps
            str = f'{old_diff} {old_dps} / {diff} {diff_pen} {dps}'
        return str

    @classmethod
    def references(klass):
        json_list = []
        for spell in klass.objects.order_by("name"):
            json_list.append({"name": spell.name, "rid": spell.rid})
        return json_list

    @classmethod
    def new(cls, name=''):
        import datetime
        item = cls()
        if name == '':
            item.name = "NOUVEAU SORT " + datetime.datetime.now().strftime('%H-%M-%S')
        else:
            item.name = name
        item.save()
        return item

    @classmethod
    def spawn(cls):
        item = cls()
        item.name = f"Nouveau ({roll(faces=12)}-{roll(faces=12)}-{roll(faces=12)})"
        item.save()
        cls.fix_texts()
        return item.id

    @classmethod
    def fix_texts(cls):
        for item in cls.objects.all():
            sections = item.description.split("§")
            item.description = " § ".join(sections)
            item.description.replace("  ", " ")
            sections = item.composantes.split("§")
            item.composantes = " § ".join(sections)
            item.composantes.replace("  ", " ")
            item.save()

        return item.id

    @classmethod
    def export_to_pdf(cls):
        import datetime
        context = {"full_name": "Arts Draconiques", "release_date": datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        context["type"] = "incantessimo"
        context["incantations"] = {}
        context["rituels"] = {}
        context["pentacles"] = {}
        for k, v in IncantessimoPath.choices:
            if k > 0:
                context["incantations"][v] = [i.export_to_json() for i in cls.objects.filter(category=1, path=k).order_by("name")]
                context["rituels"][v] = [i.export_to_json() for i in cls.objects.filter(category=2, path=k).order_by("name")]
                context["pentacles"][v] = [i.export_to_json() for i in cls.objects.filter(category=3, path=k).order_by("name")]
        template = get_template('main/PDF/extract.html')
        html = template.render(context)
        filename = os.path.join(settings.MEDIA_ROOT, 'pdf/extracts/incantessimi.pdf')
        es_pdf = open(filename, 'wb')
        pdf = pisa.pisaDocument(io.BytesIO(html.encode('utf-8')), es_pdf)
        if not pdf.err:
            es_pdf.close()
        else:
            print(pdf.err)


class IncantessimoAdmin(admin.ModelAdmin):
    from main.utils.mechanics import refix
    ordering = ["-spell_ready", "name"]
    list_display = ['id', "rid", "code", "name", "avoid_original_cost", "pentacle_code", "difficulty", "ti", "duration", "charge", "spell_ready", "songe",
                    "roll",
                    "original_casting_cost",
                    "conversion",
                    "str_charges",
                    "path", "ref", "category", "source"]
    list_editable = ["original_casting_cost", "avoid_original_cost", "ti", "pentacle_code", "songe", "roll", "spell_ready", "source"]
    list_filter = ["spell_ready", "path", "pentacle_code", "roll", "category", "difficulty", "dps", "original_casting_cost", "ground_charge",
                   "elemental_charge", "emanation_charge",
                   "consistency_charge", "hour_charge", "source"]
    search_fields = ["name", "description", "source"]
    actions = [refix]
