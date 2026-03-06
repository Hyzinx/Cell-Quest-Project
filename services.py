from repositories import CellRepository, FactorRepository


class CellService:

    def __init__(self):
        self.cell_repo = CellRepository()
        self.factor_repo = FactorRepository()

    def initialize_cell(self):
        return self.cell_repo.create_cell()

    def apply_factor(self, cell_id, factor):
        cell = self.cell_repo.get_cell(cell_id)

        # Apply damage
        cell.health -= factor.damage_health
        cell.energy -= factor.damage_energy
        cell.temperature += factor.effect_temperature

        # Prevent negative values
        cell.health = max(cell.health, 0)
        cell.energy = max(cell.energy, 0)

        # Recalculate status
        cell.status = self.calculate_status(cell)

        # Update DB
        self.cell_repo.update_cell(cell)

        return cell

    def calculate_status(self, cell):
        if cell.health <= 0:
            return "dead"
        elif cell.health < 50:
            return "stressed"
        else:
            return "alive"