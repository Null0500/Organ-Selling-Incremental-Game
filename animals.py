class Animal:
    def __init__(self, type="land", respiratory_organ_count=2, heart_count=1,
                 brain_count=1, large_intestine_count=1, small_intestine_count=1,
                 stomach_count=1, bladder_count=1, kidney_count=2, pancreas_count=1,
                 reproductive_glands=1, eggs=200000, bones=206, skin_kg=4.5):
        
        self.type = type
        self.respiratory_organ_count = respiratory_organ_count
        self.heart_count = heart_count
        self.brain_count = brain_count
        self.large_intestine_count = large_intestine_count
        self.small_intestine_count = small_intestine_count
        self.stomach_count = stomach_count
        self.bladder_count = bladder_count
        self.kidney_count = kidney_count
        self.pancreas_count = pancreas_count
        self.reproductive_glands = reproductive_glands
        self.eggs = eggs
        self.bones = bones
        self.skin_kg = skin_kg
