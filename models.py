class CellModel:
    def __init__(self, id, health, energy, temperature, status):
        self.id = id
        self.health = health
        self.energy = energy
        self.temperature = temperature
        self.status = status


class EnvironmentModel:
    def __init__(self, id, name, description):
        self.id = id
        self.name = name
        self.description = description


class FactorModel:
    def __init__(self, id, name, description, environment_id, damage_health, damage_energy, effect_temperature):
        self.id = id
        self.name = name
        self.description = description
        self.environment_id = environment_id
        self.damage_health = damage_health
        self.damage_energy = damage_energy
        self.effect_temperature = effect_temperature