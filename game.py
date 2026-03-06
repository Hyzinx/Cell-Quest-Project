from database import initialize_database
from repositories import EnvironmentRepository, FactorRepository
from services import CellService


def main():
    initialize_database()

    cell_service = CellService()
    env_repo = EnvironmentRepository()
    factor_repo = FactorRepository()

    print("🧬 Welcome to Lethal Cell Reaction Simulation")

    # Start game
    cell_id = cell_service.initialize_cell()
    print("Cell initialized!")

    environments = env_repo.get_all()

    if not environments:
        print("No environments in database. Please insert test data.")
        return

    # Show environments
    print("\nAvailable Environments:")
    for env in environments:
        print(f"{env.id}. {env.name}")

    env_choice = int(input("Select Environment ID: "))
    factors = factor_repo.get_by_environment(env_choice)

    if not factors:
        print("No factors found for this environment.")
        return

    # Show factors
    print("\nAvailable Factors:")
    for f in factors:
        print(f"{f.id}. {f.name}")

    factor_choice = int(input("Select Factor ID: "))
    selected_factor = next(f for f in factors if f.id == factor_choice)

    # Apply factor
    updated_cell = cell_service.apply_factor(cell_id, selected_factor)

    print("\n🧪 Updated Cell State:")
    print(f"Health: {updated_cell.health}")
    print(f"Energy: {updated_cell.energy}")
    print(f"Temperature: {updated_cell.temperature}")
    print(f"Status: {updated_cell.status}")

    if updated_cell.status == "dead":
        print("💀 The cell has died.")
    elif updated_cell.status == "stressed":
        print("⚠️ The cell is stressed.")
    else:
        print("✅ The cell survived.")


if __name__ == "__main__":
    main()