from database import get_connection
from models import CellModel, EnvironmentModel, FactorModel


class CellRepository:

    def create_cell(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO cells DEFAULT VALUES")
        conn.commit()
        cell_id = cursor.lastrowid
        conn.close()
        return cell_id

    def get_cell(self, cell_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM cells WHERE id=?", (cell_id,))
        row = cursor.fetchone()
        conn.close()
        return CellModel(*row)

    def update_cell(self, cell: CellModel):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE cells
            SET health=?, energy=?, temperature=?, status=?
            WHERE id=?""",
            (cell.health, cell.energy, cell.temperature, cell.status, cell.id)
        )
        conn.commit()
        conn.close()


class EnvironmentRepository:

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM environments")
        rows = cursor.fetchall()
        conn.close()
        return [EnvironmentModel(*row) for row in rows]


class FactorRepository:

    def get_by_environment(self, environment_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM factors WHERE environment_id=?", (environment_id,))
        rows = cursor.fetchall()
        conn.close()
        return [FactorModel(*row) for row in rows]