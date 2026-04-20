# checks if employee is active at the time of the invoice
def get_employee_status(self, employee_id: str) -> dict:
    cursor = self.conn.cursor()
    cursor.execute(
        "SELECT"
    )
